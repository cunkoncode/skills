#!/usr/bin/env python3
"""Local server for the manual eval page.

    python evals/serve.py [--port 4180]   serve the page at http://127.0.0.1:4180
    python evals/serve.py hash <skill>    print the hash the page uses for a skill's SKILL.md
"""
import hashlib
import json
import os
import re
import sys
import tempfile
import threading
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import parse_qs, urlparse

ROOT = Path(__file__).resolve().parent.parent
EVALS = ROOT / "evals"
SKILLS = ROOT / "skills"
NAME = re.compile(r"^[a-z0-9][a-z0-9-]*$")
WRITABLE = {"cases": list, "reviews": dict}  # results.json is written by Claude, not the page
GOALS = EVALS / "goals"  # the skill goals page: goals.json is written by Claude, notes.json by the page
NOTES_LOCK = threading.Lock()


def skill_names():
    return sorted(p.name for p in SKILLS.iterdir() if NAME.match(p.name) and (p / "SKILL.md").is_file())


# A change to how evals run makes old results stale, just as a change to the skill does.
HARNESS = [ROOT / "evals" / "run.py", ROOT / ".claude" / "skills" / "run-eval" / "SKILL.md"]


def skill_hash(name):
    h = hashlib.sha256()
    folder = SKILLS / name
    # SKILL.md first, so a skill with no other files keeps the hash it had before reference files counted.
    others = sorted(p for p in folder.rglob("*") if p.is_file() and p.name != "SKILL.md" and "__pycache__" not in p.parts)
    for path in [folder / "SKILL.md", *others, *HARNESS]:
        if path in others:
            h.update(path.relative_to(folder).as_posix().encode())
        h.update(path.read_bytes().replace(b"\r\n", b"\n"))
    return h.hexdigest()[:12]


def description(name):
    lines = (SKILLS / name / "SKILL.md").read_text(encoding="utf-8").splitlines()
    for line in lines[1:]:
        if line.strip() == "---":
            break
        if line.startswith("description:"):
            return line.split(":", 1)[1].strip()
    return ""


def read_json(path, default):
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except FileNotFoundError:
        return default


def write_json(path, value):
    path.parent.mkdir(parents=True, exist_ok=True)
    fd, tmp = tempfile.mkstemp(dir=path.parent, suffix=".tmp")
    with os.fdopen(fd, "w", encoding="utf-8") as f:
        json.dump(value, f, ensure_ascii=False, indent=2)
        f.write("\n")
    os.replace(tmp, path)


def load(name):
    d = EVALS / name
    return {
        "skill": name,
        "skill_hash": skill_hash(name),
        "description": description(name),
        "cases": read_json(d / "cases.json", []),
        "reviews": read_json(d / "reviews.json", {}),
        "results": read_json(d / "results.json", {}),
    }


def summary(name):
    x = load(name)
    h = x["skill_hash"]
    return {
        "name": name,
        "description": x["description"],
        "hash": h,
        "cases": len(x["cases"]),
        "ready": sum(1 for c in x["cases"] if c.get("ready")),
        "ran": sum(1 for r in x["results"].values() if r.get("skill_hash") == h),
        "reviewed": sum(1 for r in x["reviews"].values() if r.get("skill_hash") == h),
    }


SKIP_DIRS = {".git", "node_modules", "__pycache__"}
MAX_FILE = 200_000
_fixture_index = {}


def fixture_files(case):
    """Text files in the case's sample folder, keyed by their path inside it. Only files under evals/ are served."""
    rel = case.get("fixture") or ""
    root = (ROOT / rel).resolve()
    if not rel or not root.is_dir() or EVALS not in root.parents:
        return {}
    if rel not in _fixture_index:
        found = {}
        for dirpath, dirs, names in os.walk(root):
            dirs[:] = [d for d in dirs if d not in SKIP_DIRS]
            for n in names:
                f = Path(dirpath) / n
                if f.is_file() and not f.is_symlink() and f.stat().st_size <= MAX_FILE:
                    found[f.relative_to(root).as_posix()] = f
        _fixture_index[rel] = found
    return _fixture_index[rel]


def lookup(skill, case_id, paths):
    """For each path an answer mentions, the file of that name in the case's sample folder, or None."""
    case = next((c for c in read_json(EVALS / skill / "cases.json", []) if c.get("id") == case_id), None)
    files = fixture_files(case) if case else {}
    out = {}
    for p in paths[:60]:
        key = p[2:] if p.startswith("./") else p
        hit = key if key in files else None
        if hit is None and key and not key.startswith("/"):
            ends = [k for k in files if k.endswith("/" + key)]
            hit = ends[0] if len(ends) == 1 else None
        try:
            out[p] = {"path": hit, "content": files[hit].read_text(encoding="utf-8")} if hit else None
        except (UnicodeDecodeError, OSError):
            out[p] = None
    return out


class Handler(BaseHTTPRequestHandler):
    def reply(self, code, body, ctype="application/json; charset=utf-8"):
        if not isinstance(body, bytes):
            body = json.dumps(body, ensure_ascii=False).encode("utf-8")
        self.send_response(code)
        self.send_header("Content-Type", ctype)
        self.send_header("Content-Length", str(len(body)))
        self.send_header("Cache-Control", "no-store")
        self.end_headers()
        self.wfile.write(body)

    def route(self):
        host = (self.headers.get("Host") or "").split(":")[0]
        if host not in ("127.0.0.1", "localhost"):
            self.reply(403, {"error": "local only"})
            return None
        return [p for p in self.path.split("?")[0].split("/") if p]

    def do_GET(self):
        p = self.route()
        if p is None:
            return
        if not p:
            return self.reply(200, (EVALS / "index.html").read_bytes(), "text/html; charset=utf-8")
        if p == ["goals"]:
            return self.reply(200, (GOALS / "index.html").read_bytes(), "text/html; charset=utf-8")
        if p == ["api", "goals"]:
            findings = read_json(GOALS / "findings.json", {})
            outputs = {}
            for name in findings:
                results = read_json(EVALS / name / "results.json", {})
                outputs[name] = {
                    c["id"]: {
                        "prompt": c.get("prompt", ""),
                        "output": results.get(c["id"], {}).get("with_skill", {}).get("output", ""),
                        "files": results.get(c["id"], {}).get("with_skill", {}).get("files", []),
                    }
                    for c in read_json(EVALS / name / "cases.json", [])
                }
            return self.reply(200, {
                "findings": findings,
                "outputs": outputs,
                **read_json(GOALS / "goals.json", {"top": [], "skills": []}),
                "notes": read_json(GOALS / "notes.json", {}),
                "descriptions": {n: description(n) for n in skill_names()},
            })
        if p == ["api", "skills"]:
            return self.reply(200, [summary(n) for n in skill_names()])
        if len(p) == 4 and p[:2] == ["api", "evals"] and p[2] in skill_names() and p[3] == "lookup":
            q = parse_qs(urlparse(self.path).query)
            return self.reply(200, lookup(p[2], (q.get("case") or [""])[0], q.get("p", [])))
        if len(p) == 3 and p[:2] == ["api", "evals"] and p[2] in skill_names():
            return self.reply(200, load(p[2]))
        self.reply(404, {"error": "not found"})

    def do_PUT(self):
        p = self.route()
        if p is None:
            return
        if len(p) == 4 and p[:2] == ["api", "evals"] and p[2] in skill_names() and p[3] in WRITABLE:
            size = int(self.headers.get("Content-Length") or 0)
            try:
                value = json.loads(self.rfile.read(size))
            except ValueError:
                return self.reply(400, {"error": "invalid JSON"})
            if not isinstance(value, WRITABLE[p[3]]):
                return self.reply(400, {"error": f"{p[3]} must be a {WRITABLE[p[3]].__name__}"})
            write_json(EVALS / p[2] / f"{p[3]}.json", value)
            return self.reply(200, {"ok": True})
        if len(p) == 4 and p[:3] == ["api", "goals", "notes"] and p[3] in [*skill_names(), "_general"]:
            size = int(self.headers.get("Content-Length") or 0)
            try:
                value = json.loads(self.rfile.read(size))
            except ValueError:
                return self.reply(400, {"error": "invalid JSON"})
            if not isinstance(value, dict):
                return self.reply(400, {"error": "note must be an object"})
            with NOTES_LOCK:  # one note per request, so two tabs cannot erase each other's other skills
                notes = read_json(GOALS / "notes.json", {})
                notes[p[3]] = value
                write_json(GOALS / "notes.json", notes)
            return self.reply(200, {"ok": True})
        self.reply(404, {"error": "not found"})

    def log_message(self, *args):
        pass


if __name__ == "__main__":
    args = sys.argv[1:]
    if args[:1] == ["hash"]:
        print(skill_hash(args[1]))
        sys.exit(0)
    port = int(args[args.index("--port") + 1]) if "--port" in args else 4180
    print(f"Eval page: http://127.0.0.1:{port}   (Ctrl+C to stop)")
    ThreadingHTTPServer(("127.0.0.1", port), Handler).serve_forever()
