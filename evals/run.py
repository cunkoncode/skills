#!/usr/bin/env python3
"""Prepare and record manual eval runs. The page reads only evals/<skill>/results.json.

    python evals/run.py prepare <skill> <case-id>
        Empty and create the two work directories, copy the case's fixture into both,
        and print the skill hash and the two paths as JSON.

    python evals/run.py record <skill> <case-id> <with|without> --reply-file F
                               [--model M] [--duration-ms N] [--tokens N]
        Write one side's result into results.json right away: the reply from file F
        (word for word), every file in that side's work directory, and the usage numbers.
"""
import argparse
import hashlib
import json
import subprocess
import os
import shutil
import sys
import tempfile
from datetime import datetime, timezone
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from serve import EVALS, ROOT, read_json, skill_hash, skill_names, write_json  # noqa: E402

MAX_CHARS = 20_000
SIDES = {"with": "with_skill", "without": "without_skill"}


def work_dir(skill, case_id, side):
    # Neutral name outside any git repo, so the runner cannot tell it is a test
    # and cannot reach this repo (and the cases' expected answers) through git.
    case = find_case(skill, case_id)
    tag = hashlib.sha256(f"{skill}/{case_id}/{side}".encode()).hexdigest()[:6]
    return Path(tempfile.gettempdir()) / f"{case.get('project') or 'app'}-{tag}"


def git(d, *args):
    subprocess.run(["git", "-C", str(d), *args], check=True, capture_output=True)


def init_repo(d):
    """A fixture becomes a git repo with one commit and a local bare origin, so push never leaves the machine."""
    origin = d.with_name(d.name + ".origin.git")
    shutil.rmtree(origin, ignore_errors=True)
    subprocess.run(["git", "init", "-q", "--bare", str(origin)], check=True)
    git(d, "init", "-q", "-b", "main")
    git(d, "add", "-A")
    git(d, "-c", "user.name=dev", "-c", "user.email=dev@localhost", "commit", "-q", "-m", "initial")
    git(d, "remote", "add", "origin", str(origin))
    git(d, "push", "-q", "origin", "main")


def find_case(skill, case_id):
    for c in read_json(EVALS / skill / "cases.json", []):
        if c.get("id") == case_id:
            return c
    sys.exit(f"no case {case_id!r} in evals/{skill}/cases.json")


def prepare(skill, case_id, quiet=False):
    case = find_case(skill, case_id)
    paths = {}
    for side in SIDES:
        d = work_dir(skill, case_id, side)
        shutil.rmtree(d, ignore_errors=True)
        if d.exists():
            # A runner can leave root-owned files (npm or pip inside Docker); say so instead of crashing later.
            sys.exit(f"cannot clear {d}: remove it by hand (files may be owned by root), then rerun")
        if case.get("fixture"):
            src = (ROOT / case["fixture"]).resolve()
            if not src.is_dir():
                sys.exit(f"fixture {case['fixture']!r} is not a folder")
            shutil.copytree(src, d, ignore=shutil.ignore_patterns("_change"))
            init_repo(d)
            if (src / "_change").is_dir():
                # A fixture's _change/ becomes one commit on a feature branch, so there is a diff to review.
                git(d, "checkout", "-q", "-b", "feature")
                shutil.copytree(src / "_change", d, dirs_exist_ok=True)
                git(d, "add", "-A")
                git(d, "-c", "user.name=dev", "-c", "user.email=dev@localhost", "commit", "-q", "-m", case.get("change_message", "feature work"))
        else:
            d.mkdir(parents=True)
        paths[side] = str(d)
    if quiet:
        return paths
    print(json.dumps({"skill_hash": skill_hash(skill), **paths}, ensure_ascii=False, indent=2))


def collect_files(d, fixture):
    base = (ROOT / fixture).resolve() if fixture else None
    files = []
    for p in sorted(d.rglob("*")):
        if not p.is_file() or {".git", "node_modules", "__pycache__"} & set(p.relative_to(d).parts):
            continue
        rel = p.relative_to(d).as_posix()
        if base and any((b / rel).is_file() and (b / rel).read_bytes() == p.read_bytes() for b in (base / "_change", base)):
            continue  # unchanged fixture file
        try:
            text = p.read_text(encoding="utf-8")
        except UnicodeDecodeError:
            text = f"(binary file, {p.stat().st_size} bytes)"
        if len(text) > MAX_CHARS:
            text = text[:MAX_CHARS] + f"\n\n[cut at {MAX_CHARS} of {len(text)} characters]"
        files.append({"path": rel, "content": text})
    return files


def record(args):
    case = find_case(args.skill, args.case_id)
    reply = Path(args.reply_file).read_text(encoding="utf-8")
    d = work_dir(args.skill, args.case_id, args.side)
    side = {
        "output": reply,
        "duration_ms": args.duration_ms,
        "tokens": args.tokens,
        "files": collect_files(d, case.get("fixture")) if d.is_dir() else [],
    }
    path = EVALS / args.skill / "results.json"
    results = read_json(path, {})
    h = skill_hash(args.skill)
    entry = results.get(args.case_id, {})
    if entry.get("skill_hash") != h:
        entry = {}  # results from an older SKILL.md never mix with new ones
    entry.update({"skill_hash": h, "ran_at": datetime.now(timezone.utc).isoformat(timespec="seconds")})
    if args.model:
        entry["model"] = args.model
    entry[SIDES[args.side]] = side
    results[args.case_id] = entry
    write_json(path, results)
    other = SIDES["without" if args.side == "with" else "with"]
    print(f"recorded {args.side} for {args.skill}/{args.case_id}" + ("" if other in entry else f"; {other} still missing"))


def build_prompt(skill, case, side):
    text = case["prompt"]
    if case.get("context"):
        text = f"Context from earlier in this conversation:\n{case['context']}\n\n{text}"
    return f"/cunk:{skill} {text}" if side == "with" else text


def run_side(skill, case, side, model, scratch):
    """Run one side as a real headless Claude Code session inside its work directory.
    The runner sees only that directory: no parent session, no hint it is a test."""
    d = work_dir(skill, case["id"], side)
    # --strict-mcp-config: no MCP connectors, so a runner can never write to an outside system.
    cmd = ["claude", "-p", "--model", model, "--output-format", "json", "--strict-mcp-config",
           "--permission-mode", "acceptEdits", "--allowedTools", "Bash"]
    if side == "with":
        # Read-only access to the plugin's skills, so a skill can read ../core-*/SKILL.md
        # as it would after the user approves the read. Nothing outside skills/ is opened.
        cmd += ["--plugin-dir", str(ROOT), "--allowedTools", f"Read(/{ROOT / 'skills'}/**)"]
    cmd += ["--", build_prompt(skill, case, side)]
    p = subprocess.run(cmd, cwd=d, capture_output=True, text=True, timeout=900)
    try:
        out = json.loads(p.stdout)
    except json.JSONDecodeError:
        out = {"result": f"(runner failed, exit {p.returncode})\n{p.stdout[-2000:]}\n{p.stderr[-2000:]}"}
    reply = scratch / f"{case['id']}-{side}.txt"
    reply.write_text(out.get("result") or "", encoding="utf-8")
    u = out.get("usage") or {}
    tokens = sum(u.get(k) or 0 for k in ("input_tokens", "output_tokens", "cache_read_input_tokens", "cache_creation_input_tokens")) or None
    record(argparse.Namespace(skill=skill, case_id=case["id"], side=side, reply_file=str(reply),
                              model=model, duration_ms=out.get("duration_ms"), tokens=tokens))


def run(args):
    from concurrent.futures import ThreadPoolExecutor
    cases = [c for c in read_json(EVALS / args.skill / "cases.json", [])
             if (c["id"] in args.cases if args.cases else c.get("ready"))]
    if not cases:
        sys.exit("no cases to run")
    for c in cases:
        prepare(args.skill, c["id"], quiet=True)
    scratch = Path(tempfile.mkdtemp(prefix="replies-"))
    with ThreadPoolExecutor(max_workers=args.jobs) as ex:
        futs = [ex.submit(run_side, args.skill, c, side, args.model, scratch) for c in cases for side in SIDES]
        for f in futs:
            f.result()


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)
    p = sub.add_parser("prepare")
    p.add_argument("skill", choices=skill_names())
    p.add_argument("case_id")
    r = sub.add_parser("record")
    r.add_argument("skill", choices=skill_names())
    r.add_argument("case_id")
    r.add_argument("side", choices=list(SIDES))
    r.add_argument("--reply-file", required=True)
    r.add_argument("--model")
    r.add_argument("--duration-ms", type=int)
    r.add_argument("--tokens", type=int)
    a = sub.add_parser("run")
    a.add_argument("skill", choices=skill_names())
    a.add_argument("cases", nargs="*")
    a.add_argument("--model", default="haiku")
    a.add_argument("--jobs", type=int, default=8)
    args = ap.parse_args()
    if args.cmd == "prepare":
        prepare(args.skill, args.case_id)
    elif args.cmd == "run":
        run(args)
    else:
        record(args)


if __name__ == "__main__":
    main()
