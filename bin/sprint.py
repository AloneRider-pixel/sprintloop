#!/usr/bin/env python3
"""Small helpers for the sprintloop skills. Standard library only.

    sprint.py probe URL [--expect-status 200] [--expect-body TEXT] [--retries 3]
    sprint.py claims [REPO]        lines of README that carry a number, URL or capability word
    sprint.py tests [REPO]         count test functions at head, by language
    sprint.py diffstat [REPO]      changed files and line counts against the default branch

Every command prints what it looked at. None of them writes to a repo.
"""
import argparse
import json
import os
import re
import subprocess
import sys
import time
import urllib.error
import urllib.request

CAPABILITY = re.compile(
    r"\b(deployed|production|users|scales?|handles?|serves?|supports?|measured|"
    r"benchmark|accuracy|latency|uptime|coverage|faster|reduction)\b", re.I)
NUMBER = re.compile(r"\b\d[\d,.]*\s*(%|ms|s\b|x\b|k\b|M\b|users?|requests?|tests?|endpoints?|records?|rows?)|\b\d{2,}\b", re.I)
URL = re.compile(r"https?://[^\s)\]\"'<>]+")
SKIP_DIRS = {".git", "node_modules", "venv", ".venv", "__pycache__", "dist", "build", ".next", "target"}


def readme(repo):
    for name in ("README.md", "readme.md", "README.rst", "README"):
        p = os.path.join(repo, name)
        if os.path.exists(p):
            return p
    return None


def cmd_probe(args):
    last = None
    for attempt in range(1, args.retries + 1):
        started = time.time()
        try:
            req = urllib.request.Request(args.url, method="GET",
                                         headers={"User-Agent": "sprintloop-probe/1"})
            with urllib.request.urlopen(req, timeout=args.timeout) as r:
                body = r.read(4000).decode("utf-8", "replace")
                status = r.status
        except urllib.error.HTTPError as e:
            body = e.read(2000).decode("utf-8", "replace") if hasattr(e, "read") else ""
            status = e.code
        except Exception as e:  # network, DNS, timeout
            body, status = f"{type(e).__name__}: {e}", None
        elapsed = round(time.time() - started, 2)
        print(f"attempt {attempt}/{args.retries} {args.url} -> {status} in {elapsed}s")
        print(f"  body[:200]: {body[:200]!r}")
        last = (status, body)
        ok_status = args.expect_status is None or status == args.expect_status
        ok_body = args.expect_body is None or args.expect_body in body
        if ok_status and ok_body:
            print("VERDICT: as expected")
            return 0
        if attempt < args.retries:
            print(f"  not as expected; sleeping {args.wait}s before the next attempt")
            time.sleep(args.wait)
    print(f"VERDICT: not as expected after {args.retries} attempts (last status {last[0]})")
    return 1


def cmd_claims(args):
    p = readme(args.repo)
    if not p:
        print(f"no README in {args.repo}")
        return 2
    print(f"# {p}")
    hits = 0
    with open(p, encoding="utf-8", errors="replace") as f:
        for n, line in enumerate(f, 1):
            s = line.strip()
            if not s or s.startswith(("![", "[![")):
                continue
            if NUMBER.search(s) or URL.search(s) or CAPABILITY.search(s):
                hits += 1
                print(f"{n}: {s[:220]}")
    print(f"# {hits} lines to re-read. Each one needs a command and a verdict, or 'unverifiable here'.")
    return 0


def walk(repo):
    for root, dirs, files in os.walk(repo):
        dirs[:] = [d for d in dirs if d not in SKIP_DIRS]
        for f in files:
            yield os.path.join(root, f)


def cmd_tests(args):
    repo = os.path.abspath(args.repo)
    sha = subprocess.run(["git", "-C", repo, "rev-parse", "--short", "HEAD"],
                         capture_output=True, text=True).stdout.strip() or "unknown"
    py = js = 0
    files = 0
    for path in walk(repo):
        if path.endswith(".py"):
            try:
                src = open(path, encoding="utf-8", errors="replace").read()
            except OSError:
                continue
            n = len(re.findall(r"^\s*(?:async\s+)?def\s+test_\w+", src, re.M))
            if n:
                py += n; files += 1
        elif path.endswith((".ts", ".js", ".tsx", ".jsx")) and (".test." in path or ".spec." in path):
            try:
                src = open(path, encoding="utf-8", errors="replace").read()
            except OSError:
                continue
            n = len(re.findall(r"\b(it|test)\s*\(", src))
            if n:
                js += n; files += 1
    print(f"{repo} at {sha}: {py} python test functions, {js} js/ts test cases, across {files} files")
    print("This counts definitions, not collected cases: parametrisation makes the real number higher.")
    print("CI runs the collected count. If a README states a number, say which of the two it is.")
    return 0


def cmd_diffstat(args):
    repo = os.path.abspath(args.repo)
    base = args.base
    if not base:
        out = subprocess.run(["git", "-C", repo, "symbolic-ref", "refs/remotes/origin/HEAD"],
                             capture_output=True, text=True).stdout.strip()
        base = out.split("/")[-1] if out else "main"
    r = subprocess.run(["git", "-C", repo, "diff", "--stat", f"{base}...HEAD"],
                       capture_output=True, text=True)
    print(f"# {repo} vs {base}")
    print(r.stdout.strip() or "(no changes)")
    log = subprocess.run(["git", "-C", repo, "log", "--oneline", f"{base}..HEAD"],
                         capture_output=True, text=True)
    print("# commits on the branch")
    print(log.stdout.strip() or "(none)")
    return 0


def main():
    ap = argparse.ArgumentParser(description="sprintloop helpers")
    sub = ap.add_subparsers(dest="cmd", required=True)

    p = sub.add_parser("probe", help="GET a URL, with retries for a cold start")
    p.add_argument("url")
    p.add_argument("--expect-status", type=int, default=None)
    p.add_argument("--expect-body", default=None)
    p.add_argument("--retries", type=int, default=3)
    p.add_argument("--wait", type=float, default=20.0)
    p.add_argument("--timeout", type=float, default=60.0)
    p.set_defaults(fn=cmd_probe)

    for name, fn, helptext in (("claims", cmd_claims, "lines of the README that need re-reading"),
                               ("tests", cmd_tests, "count test functions at head"),
                               ("diffstat", cmd_diffstat, "changed files against the default branch")):
        s = sub.add_parser(name, help=helptext)
        s.add_argument("repo", nargs="?", default=".")
        if name == "diffstat":
            s.add_argument("--base", default=None)
        s.set_defaults(fn=fn)

    args = ap.parse_args()
    sys.exit(args.fn(args))


if __name__ == "__main__":
    main()
