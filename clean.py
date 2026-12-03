"""clean.py: runs the three clean checks and prints one scorecard (a declared checklist).

    python3 clean.py                          # the kit's own lanes
    python3 clean.py --example broken/loop    # a broken copy: one file swapped in, one check trips

Clean is read-only and stands beside the prover, not inside it. For the prover's
checks (ends, cancel, sync, rewind, take-away, pairs), see the memoryless-recursion-kit.
"""
import shutil, sys, tempfile
from pathlib import Path
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE / "checks"))
import parts, starve, structure

def scorecard(root):
    rows = []
    for name, check in (("Parts", parts), ("Starve", starve), ("Structure", structure)):
        print(f"\n== {name}")
        rows.append((name, check.run(root)))
    print("\n| Check | Result |\n|---|---|")
    for name, ok in rows:
        print(f"| {name} | {'✓' if ok else '✗'} |")
    print("\nCLEAN ✓" if all(ok for _, ok in rows) else "\nCLEAN ✗")
    return all(ok for _, ok in rows)

if __name__ == "__main__":
    if "--example" in sys.argv:
        ex = HERE / sys.argv[sys.argv.index("--example") + 1]
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp) / "kit"
            for lane in ("letterbox", "summary"):
                shutil.copytree(HERE / lane, root / lane, ignore=shutil.ignore_patterns("__pycache__", ".*.json", "summary.txt"))
            for f in ex.rglob("*"):
                if f.is_file() and f.name != "WHAT_BREAKS.md":
                    (root / f.relative_to(ex)).write_bytes(f.read_bytes())
            print(f"Example: {ex.relative_to(HERE)} (see its WHAT_BREAKS.md)")
            ok = scorecard(root)
    else:
        ok = scorecard(HERE)
    sys.exit(0 if ok else 1)
