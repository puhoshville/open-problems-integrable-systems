#!/usr/bin/env python3
"""Start a solution: python3 tools/new.py 4.13 pentagram-maps"""
import re, shutil, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def main() -> None:
    if len(sys.argv) != 3:
        sys.exit(__doc__)
    number, slug = sys.argv[1:]
    if not re.fullmatch(r"[2-7]\.\d+", number) or not re.fullmatch(r"[a-z0-9]+(-[a-z0-9]+)*", slug):
        sys.exit("usage: new.py <number, e.g. 4.13> <slug in lower case, e.g. pentagram-maps>")
    heading = re.search(rf"(?m)^### {re.escape(number)} — (.*)$",
                        (ROOT / f"survey/section-{number[0]}.md").read_text(encoding="utf-8"))
    if not heading:
        sys.exit(f"problem {number} is not in the survey")
    target = ROOT / "solutions" / f"{number}-{slug}"
    for other in (ROOT / "solutions").glob(f"{number}-*"):
        print(f"note: {other.relative_to(ROOT)} already exists for this problem")
    if target.exists():
        sys.exit(f"{target.relative_to(ROOT)} exists, nothing changed")
    shutil.copytree(ROOT / "solutions/_template", target, ignore=shutil.ignore_patterns(".lake", "__pycache__"))
    title = heading[1].strip()
    for name in ("README.md", "problem.toml"):
        f = target / name
        text = f.read_text(encoding="utf-8")
        t = title.replace("\\", "\\\\").replace('"', '\\"') if name.endswith(".toml") else title
        f.write_text(text.replace("{{number}}", number).replace("{{title}}", t), encoding="utf-8")
    print(f"created {target.relative_to(ROOT)}\nnext: fill in problem.toml and README.md, then write lean/Solution/Statement.lean")


main()
