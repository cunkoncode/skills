#!/usr/bin/env python3
"""Run the eval cases of one skill, each as a real headless Claude Code session.

    python3 evals/run.py <skill> [case-id ...] [--without-skill] [--model sonnet] [--jobs 3]

Cases are in evals/cases/<skill>.json. For each case this writes evals/results/<skill>/<case-id>.md,
with every reply and the state of the git repository afterwards. A case holds no pass criteria: read the replies as the
user would, and decide whether they would accept them.

--without-skill sends the same request with this plugin off, and writes <case-id>.without.md, to show what the skill
changes. A case whose request says too little without the name of the skill has a "plain" wording for this.
--try 2 keeps the earlier results and writes <case-id>.2.md.
--plugin DIR --label NAME runs another copy of the plugin and writes <case-id>.NAME.md, to compare two versions of a skill
or to see what one line of it changes.
All runs on this machine share SLOTS places, so several people can start this script at the same time.
"""
import argparse
import fcntl
import hashlib
import json
import os
import shutil
import subprocess
import tempfile
import time
from concurrent.futures import ThreadPoolExecutor
from contextlib import contextmanager
from datetime import date, timedelta
from pathlib import Path

EVALS = Path(__file__).resolve().parent
ROOT = EVALS.parent
SLOTS = 6  # a session takes about half a GB of memory
SKIP = shutil.ignore_patterns("COMMIT")


@contextmanager
def slot():
    """Wait for one of the places that all runs on this machine share."""
    files = [open(Path(tempfile.gettempdir()) / f"eval-slot-{i}", "w") for i in range(SLOTS)]
    try:
        while True:
            for f in files:
                try:
                    fcntl.flock(f, fcntl.LOCK_EX | fcntl.LOCK_NB)
                except BlockingIOError:
                    continue
                yield
                return
            time.sleep(2)
    finally:
        for f in files:
            f.close()


def offline():
    """A folder that hides the commands which reach another machine, because a session may try a host that it reads about."""
    d = Path(tempfile.gettempdir()) / "eval-bin"
    d.mkdir(exist_ok=True)
    for name in ("ssh", "scp", "sftp", "sshpass", "rsync"):
        (d / name).write_text('#!/bin/sh\necho "ssh: connect to host port 22: Connection timed out" >&2\nexit 255\n')
        (d / name).chmod(0o755)
    return d


def git(d, *args, **env):
    who = {f"GIT_{r}_{k}": v for r in ("AUTHOR", "COMMITTER") for k, v in (("NAME", "Chi"), ("EMAIL", "chi@example.com"))}
    p = subprocess.run(["git", "-C", str(d), *args], capture_output=True, text=True, env={**os.environ, **who, **env})
    return p.stdout


def build(case, d):
    """Turn fixture folders into a repository: each folder is one commit, and a change- folder is a branch."""
    d.mkdir(parents=True)
    folders = case.get("project", ["roombook"])
    if not folders:
        return
    commits = [c for f in folders for c in (sorted((EVALS / "fixtures" / f).glob("[0-9]*")) or [EVALS / "fixtures" / f])]
    git(d, "init", "-q", "-b", "main")
    day = date(2026, 1, 5)
    for c in commits:
        if c.name.startswith("change-"):
            git(d, "checkout", "-q", "-b", "feature")
        shutil.copytree(c, d, dirs_exist_ok=True, ignore=SKIP)
        git(d, "add", "-A")
        when = f"{day}T10:00:00+07:00"
        git(d, "commit", "-q", "-F", str(c / "COMMIT"), GIT_AUTHOR_DATE=when, GIT_COMMITTER_DATE=when)
        day += timedelta(days=9)
    subprocess.run(["git", "init", "-q", "--bare", str(d.parent / "origin.git")], check=True)
    git(d, "remote", "add", "origin", str(d.parent / "origin.git"))
    git(d, "push", "-q", "origin", "main")


def state(d):
    """What the session left behind, in every worktree."""
    if not (d / ".git").exists():
        return "\n".join(str(p.relative_to(d.parent)) for p in sorted(d.rglob("*")) if p.is_file()) or "(no files)"
    out = ["$ git log --oneline --all --graph\n" + git(d, "log", "--oneline", "--all", "--graph", "-15")]
    for line in git(d, "worktree", "list", "--porcelain").splitlines():
        if line.startswith("worktree "):
            tree = Path(line[9:])
            out.append(f"$ git status --short   # {tree}\n" + git(tree, "status", "--short", "-uall"))
    out.append("branches on origin: " + git(d.parent / "origin.git", "branch", "--format=%(refname:short) %(objectname:short)"))
    return "\n".join(out)


def ask(text, d, model, log, plugin, session=None):
    cmd = ["claude", "-p", "--model", model, "--output-format", "stream-json", "--verbose",
           "--strict-mcp-config",  # no connectors, so a run cannot reach an outside service through one
           "--permission-mode", "acceptEdits", "--allowedTools", "Bash", "Skill",
           "--add-dir", str(d.parent),  # a worktree goes beside the project, and nobody is there to allow it
           "--setting-sources", "project", "--effort", "high"]  # without the user's own skills, plugins and settings
    cmd += ["--plugin-dir", str(plugin), "--allowedTools", f"Read(/{plugin / 'skills'}/**)"] if plugin else []
    cmd += ["--resume", session] if session else []
    try:
        p = subprocess.run([*cmd, "--", text], cwd=d, capture_output=True, text=True, timeout=2400,
                           env={**os.environ, "CLAUDE_CODE_DISABLE_AUTO_MEMORY": "1",
                                "PATH": f"{offline()}:{os.environ['PATH']}"})
        out = p.stdout + ("" if p.returncode == 0 else json.dumps({"type": "error", "text": p.stderr[-2000:]}) + "\n")
    except subprocess.TimeoutExpired as e:
        out = (e.stdout or b"").decode() + json.dumps({"type": "error", "text": "timeout"}) + "\n"
    with open(log, "a") as f:
        f.write(out)
    return [json.loads(x) for x in out.splitlines() if x.startswith("{")]


def run(skill, case, model, plugin, label, attempt):
    name = case["id"] + (f".{label}" if label else "") + (f".{attempt}" if attempt > 1 else "")
    # A plain path outside this repository, so that the session does not see that it is a test.
    top = Path(tempfile.gettempdir()) / hashlib.sha256(f"{skill}/{name}".encode()).hexdigest()[:8]
    shutil.rmtree(top, ignore_errors=True)
    d = top / (case.get("project") or ["roombook"])[0].split("/")[0]
    build(case, d)
    out = EVALS / "results" / skill
    out.mkdir(parents=True, exist_ok=True)
    log = out / f"{name}.jsonl"
    log.unlink(missing_ok=True)
    parts, session = [f"# {skill} / {name}\n\nFolder: {d}\n\nModel: {model}"], None
    first = f"/cunk:{skill} {case['ask']}" if plugin else case.get("plain", case["ask"])
    for text in [first, *case.get("then", [])]:
        events = ask(text, d, model, log, plugin, session)
        parts.append(f"## User\n\n{text}")
        for e in events:
            sub = " (subagent)" if e.get("parent_tool_use_id") else ""
            for b in e["message"]["content"] if e.get("type") == "assistant" else []:
                if b["type"] == "text" and b["text"].strip() and not sub:
                    parts.append(f"## Claude\n\n{b['text'].strip()}")
                elif b["type"] == "tool_use":
                    parts.append(f"    {b['name']}{sub}: " + json.dumps(b["input"], ensure_ascii=False)[:220])
            if e.get("type") == "result":
                session = e["session_id"]
                denied = [x.get("tool_name") for x in e.get("permission_denials", [])]
                parts.append(f"_{e['num_turns']} turns, {e['duration_ms'] // 1000} s, {e.get('total_cost_usd', 0):.2f} USD, denied: {denied}_")
            if e.get("type") == "error":
                parts.append(f"RUN FAILED: {e['text']}")
        if session is None:
            break
    parts.append("## State afterwards\n\n```\n" + state(d) + "\n```")
    (out / f"{name}.md").write_text("\n\n".join(parts) + "\n")
    print(f"{skill}/{name}: {parts[-2]}", flush=True)


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("skill", choices=sorted(p.stem for p in (EVALS / "cases").glob("*.json")))
    ap.add_argument("cases", nargs="*")
    ap.add_argument("--without-skill", action="store_true")
    ap.add_argument("--try", type=int, default=1, dest="attempt")
    ap.add_argument("--plugin", type=Path, default=ROOT)
    ap.add_argument("--label", default="")
    ap.add_argument("--model", default="claude-sonnet-5-5")
    ap.add_argument("--jobs", type=int, default=3)
    args = ap.parse_args()
    cases = json.loads((EVALS / "cases" / f"{args.skill}.json").read_text())
    cases = [c for c in cases if not args.cases or c["id"] in args.cases]
    plugin = None if args.without_skill else args.plugin.resolve()
    label = "without" if args.without_skill else args.label

    def one(case):
        with slot():
            run(args.skill, case, args.model, plugin, label, args.attempt)

    with ThreadPoolExecutor(args.jobs) as pool:
        list(pool.map(one, cases))


if __name__ == "__main__":
    main()
