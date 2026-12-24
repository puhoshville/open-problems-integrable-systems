#!/usr/bin/env python3
"""Check the solutions. Needs Python 3.11+ and nothing else; --lean also needs elan.

python3 tools/check.py                       fast checks of every folder and of the table in README.md
python3 tools/check.py --write               the same, and rewrite the table
python3 tools/check.py 5.9 --lean            also build the Lean project of 5.9 and list its axioms
python3 tools/check.py --lean --changed main build only the folders changed since the branch main
"""
import argparse, re, subprocess, sys, tomllib
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SOLUTIONS = ROOT / "solutions"
STATUSES = {"draft": "📝 Draft", "verified": "✅ Verified in Lean", "reviewed": "🔎 Verified and reviewed", "published": "📖 Published"}
AXIOMS = {"propext", "Classical.choice", "Quot.sound"}
BEGIN, END = "<!-- solutions:begin (written by tools/check.py --write) -->", "<!-- solutions:end -->"


def load(folder: Path) -> tuple[dict, list[str]]:
    """Read problem.toml and return it with the list of errors found without running Lean."""
    err: list[str] = []
    try:
        p = tomllib.loads((folder / "problem.toml").read_text(encoding="utf-8"))
    except (OSError, tomllib.TOMLDecodeError) as e:
        return {}, [f"problem.toml: {e}"]
    for key in ("number", "title", "answer", "status", "authors", "ai"):
        if not p.get(key):
            err.append(f"problem.toml: '{key}' is missing or empty")
    status = p.get("status")
    if status not in STATUSES:
        err.append(f"problem.toml: status must be one of {', '.join(STATUSES)}")
    if not folder.name.startswith(f"{p.get('number')}-"):
        err.append("the folder name must begin with the problem number")
    readme = folder / "README.md"
    text = readme.read_text(encoding="utf-8") if readme.exists() else ""
    if not text:
        err.append("README.md is missing")
    external, lean = p.get("repository"), p.get("lean", {})
    if external and not re.fullmatch(r"[0-9a-f]{40}", p.get("commit", "")):
        err.append("problem.toml: an external repository needs a full 40-character commit")
    if status in STATUSES and status != "draft":
        if "TODO" in text:
            err.append("README.md still contains TODO")
        if not lean.get("theorems"):
            err.append("problem.toml: [lean] theorems is empty")
        if not external:
            if not any(f.suffix in {".md", ".tex", ".pdf"} for f in (folder / "paper").glob("*")):
                err.append("paper/ has no proof written for people")
            err += statement_errors(folder / "lean/Solution/Statement.lean")
            err += review_errors(folder / "REVIEW.md")
    if status in {"reviewed", "published"} and not set(p.get("reviewers", [])) - set(p.get("authors", [])):
        err.append("problem.toml: 'reviewers' must name someone who is not an author")
    if status == "published" and not p.get("reference"):
        err.append("problem.toml: a published solution needs 'reference'")
    return p, err


def review_errors(f: Path) -> list[str]:
    if not f.exists():
        return ["REVIEW.md is missing, copy it from solutions/_template"]
    text = f.read_text(encoding="utf-8")
    if "TODO" in text:
        return ["REVIEW.md still contains TODO"]
    err = []
    for name in ("Critical", "Suggestion", "Nit"):
        row = re.search(rf"(?m)^\|\s*{name}\s*\|\s*(\d+)\s*\|\s*(\d+)\s*\|\s*(\d+)\s*\|\s*(\d+)\s*\|", text)
        if not row:
            err.append(f"REVIEW.md: the row {name} needs four numbers")
            continue
        found, fixed, rejected, still_open = map(int, row.groups())
        if found != fixed + rejected + still_open:
            err.append(f"REVIEW.md: in the row {name}, found is not fixed + rejected + open")
        if name == "Critical" and still_open:
            err.append("REVIEW.md: a critical finding is open, the status must be draft")
    return err


def statement_errors(f: Path) -> list[str]:
    if not f.exists():
        return ["lean/Solution/Statement.lean is missing"]
    text = f.read_text(encoding="utf-8")
    bad = [i for i in re.findall(r"(?m)^\s*(?:public\s+)?import\s+(\S+)", text) if i.split(".")[0] != "Mathlib"]
    err = [f"Statement.lean may import only Mathlib, not {i}" for i in bad]
    if "PLACEHOLDER" in text:
        err.append("Statement.lean is still the placeholder of the template")
    return err


def run(cmd: list[str], cwd: Path, **kw) -> subprocess.CompletedProcess:
    print("  $", " ".join(cmd), flush=True)
    return subprocess.run(cmd, cwd=cwd, text=True, **kw)


def check_lean(folder: Path, p: dict) -> list[str]:
    """Build the project and make Lean itself report the axioms of the main theorems."""
    lean = p.get("lean", {})
    if p.get("repository"):
        clone = ROOT / ".cache" / folder.name
        if not clone.exists() and run(["git", "clone", "-q", p["repository"], str(clone)], ROOT).returncode:
            return ["cannot clone the external repository"]
        if run(["git", "checkout", "-q", p["commit"]], clone).returncode:
            return ["cannot check out the commit from problem.toml"]
        project = clone / lean.get("dir", "lean")
    else:
        project = folder / "lean"
    if not (project / "lean-toolchain").exists():
        return [] if p["status"] == "draft" else [f"no Lean project in {project}"]
    have_mathlib = (project / ".lake/packages/mathlib/.lake/build/lib").exists()
    if not have_mathlib and run(["lake", "exe", "cache", "get"], project, stdout=subprocess.DEVNULL).returncode:
        print("  warning: no Mathlib cache, the build may take hours")
    if run(["lake", "build"], project, stdout=subprocess.DEVNULL).returncode:
        return ["lake build failed"]
    theorems = lean.get("theorems", [])
    code = f"import {lean.get('module', 'Solution')}\n"
    if s := lean.get("statement"):
        code += f"example : {s} := {theorems[0]}\n" if theorems else f"#check ({s} : Prop)\n"
    code += "".join(f"#print axioms {t}\n" for t in theorems)
    r = run(["lake", "env", "lean", "--stdin"], project, input=code, capture_output=True)
    print("  " + r.stdout.strip().replace("\n", "\n  "))
    if r.returncode:
        return ["Lean rejects the theorems named in problem.toml, see the message above"]
    err, out = [], " ".join(r.stdout.split())
    for t in theorems:
        m = re.search(rf"'{re.escape(t)}' (?:depends on axioms: \[(.*?)\]|does not depend on any axioms)", out)
        extra = {a.strip() for a in (m[1] or "").split(",") if a.strip()} - AXIOMS if m else {"no report from Lean"}
        if extra:
            msg = f"{t}: not allowed: {', '.join(sorted(extra))}"
            if p["status"] == "draft":
                print("  draft,", msg)
            else:
                err.append(msg)
    return err


def table(items: list[tuple[Path, dict]]) -> str:
    rows = ["| Problem | Answer | Status | Authors |", "|---|---|---|---|"]
    for folder, p in items:
        rows.append(f"| [{p['number']} — {p['title']}](solutions/{folder.name}/) | {p['answer']} | {STATUSES[p['status']]} | {', '.join(p['authors'])} |")
    return "\n".join([BEGIN, *rows, END])


def main() -> None:
    a = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    a.add_argument("numbers", nargs="*")
    a.add_argument("--lean", action="store_true")
    a.add_argument("--write", action="store_true")
    a.add_argument("--changed", metavar="BASE")
    o = a.parse_args()
    folders = sorted((d for d in SOLUTIONS.iterdir() if d.is_dir() and d.name != "_template"),
                     key=lambda d: [int(x) for x in re.findall(r"\d+", d.name)[:2]])
    if missing := [n for n in o.numbers if not any(d.name.startswith(n + "-") for d in folders)]:
        sys.exit(f"no solution folder for {', '.join(missing)}")
    chosen = [d for d in folders if not o.numbers or any(d.name.startswith(n + "-") for n in o.numbers)]
    if o.changed:
        diff = subprocess.run(["git", "diff", "--name-only", f"{o.changed}...HEAD"], cwd=ROOT, text=True, capture_output=True, check=True).stdout
        chosen = [d for d in chosen if f"solutions/{d.name}/" in diff]
    failed, items = False, []
    for d in folders:
        p, err = load(d)
        if not err:
            items.append((d, p))
            if o.lean and d in chosen:
                print(f"{d.name}: Lean", flush=True)
                err = check_lean(d, p)
        if d in chosen or err:
            print(f"{'FAIL' if err else 'ok  '} {d.name}" + "".join(f"\n     - {e}" for e in err), flush=True)
        failed |= bool(err)
    if len(items) == len(folders):
        f = ROOT / "README.md"
        old = f.read_text(encoding="utf-8")
        new = old[:old.index(BEGIN)] + table(items) + old[old.index(END) + len(END):]
        if o.write:
            f.write_text(new, encoding="utf-8")
        elif new != old:
            failed = True
            print("FAIL the table in README.md is out of date: run python3 tools/check.py --write")
    sys.exit(failed)


main()
