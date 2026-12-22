#!/usr/bin/env python3
"""Question queue for the live explorer: one Markdown file per question.

  queue.py new  <folder> <subject> [--blocking] [--from WHO]   create NNN-subject.md, print its path
  queue.py list <folder> [--all]                               open questions, blocking first
"""
import argparse, os, re, sys, unicodedata
from datetime import datetime
from pathlib import Path

TEMPLATE = """# {num:03d}: {subject}

- State: open
- Blocking: {blocking}
- From: {who}
- Asked: {now}
- Time spent:

## Question
<what to measure, on which element, in which situation; what it changes in the build>

## Provisional behaviour
<what is built meanwhile, and the one place where it lives>

## Answer
<result; measured cases and number of trials; not settled; consequence for the build>

## Evidence
<paths, and the command to replay>
"""
NAME = re.compile(r"(\d{3,})-.+\.md$")


def questions(folder):
    return sorted((int(m[1]), p) for p in folder.glob("*.md") if (m := NAME.match(p.name)))


def field(text, name):
    m = re.search(rf"^- {name}:[ \t]*(.*)$", text, re.M | re.I)
    return m[1].strip() if m else ""


def new(a):
    a.folder.mkdir(parents=True, exist_ok=True)
    ascii_ = unicodedata.normalize("NFKD", a.subject).encode("ascii", "ignore").decode()
    slug = re.sub(r"[^a-z0-9]+", "-", ascii_.lower()).strip("-")[:50].strip("-") or "question"
    fd = None
    try:  # two agents may ask at the same time: lock the folder itself
        import fcntl
        fd = os.open(a.folder, os.O_RDONLY)
        fcntl.flock(fd, fcntl.LOCK_EX)
    except (ImportError, OSError):
        pass
    try:
        num = max((n for n, _ in questions(a.folder)), default=0) + 1
        path = a.folder / f"{num:03d}-{slug}.md"
        path.write_text(TEMPLATE.format(num=num, subject=a.subject, blocking="yes" if a.blocking else "no",
                                        who=a.who, now=datetime.now().strftime("%Y-%m-%d %H:%M")), encoding="utf-8")
    finally:
        if fd is not None:
            os.close(fd)
    print(path)


def list_(a):
    if not a.folder.is_dir():
        sys.exit(f"no queue folder: {a.folder}")
    rows = []
    for num, p in questions(a.folder):
        text = p.read_text(encoding="utf-8")
        state = field(text, "State").lower() or "unknown"
        done = state.startswith("answered")
        if a.all or not done:
            blocking = field(text, "Blocking").lower().startswith("yes")
            rows.append((done, not blocking, num, "blocking" if blocking else "ordinary", state, p))
    for _, _, _, kind, state, p in sorted(rows):
        print(f"{kind:8}  {state:10}  {p}")
    if not rows:
        print("queue empty")


ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
sub = ap.add_subparsers(required=True)
p = sub.add_parser("new"); p.add_argument("folder", type=Path); p.add_argument("subject")
p.add_argument("--blocking", action="store_true"); p.add_argument("--from", dest="who", default="unknown"); p.set_defaults(run=new)
p = sub.add_parser("list"); p.add_argument("folder", type=Path); p.add_argument("--all", action="store_true"); p.set_defaults(run=list_)
a = ap.parse_args()
a.run(a)
