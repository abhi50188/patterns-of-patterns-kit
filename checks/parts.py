"""parts.py: look-alike lanes are built from the same parts.

n = the lanes (every folder with a shape.txt). One step = lane L: look in L's shape
and in L's code (not its comments) for each part. Base case: none left -> PARTS ✓,
or the list of what's missing. A part a lane gets somewhere else is allowed only as
a written exception with its reason; an exception the code no longer needs is flagged
to come off, so the list can't quietly grow to silence the check.
"""
import re, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import shapes

PARTS = ["read level", "named base case", "named stops"]
# (lane, part) -> the reason it's allowed to be missing. One entry per real reason; empty here.
EXCEPT = {}

def code(lane):
    """The lane's Python, comments and docstrings left out."""
    text = ""
    for f in sorted(lane.glob("*.py")):
        src = re.sub(r'"""[\s\S]*?"""', "", f.read_text())
        text += "\n".join(l.split("#")[0] if not l.lstrip().startswith(("print", "sys.exit")) else l for l in src.splitlines()) + "\n"
    return text

def has(s, part, src):
    if part == "read level":
        return any(lv["name"] == "read" and (s["dir"] / lv["script"]).exists() for lv in s["levels"])
    if part == "named base case":
        return bool(s["base"]) and re.search(r"print\(f?[\"'][^\n]*" + re.escape(s["base"]), src) is not None
    if part == "named stops":
        return re.search(r"sys\.exit\(f?[\"']STOP:", src) is not None

def run(root):
    flags, stale = [], []
    for lane in shapes.lanes(root):
        s, src = shapes.read(lane), code(lane)
        for part in PARTS:
            ok = has(s, part, src)
            if not ok and (s["name"], part) not in EXCEPT:
                flags.append(f"{s['name']}: no {part}")
            if ok and (s["name"], part) in EXCEPT:
                stale.append(f"{s['name']}: exception for {part} no longer needed")
    for f in flags + stale:
        print("  FLAG", f)
    ok = not flags and not stale
    print("PARTS ✓" if ok else f"PARTS ✗ ({len(flags) + len(stale)} to look at)")
    return ok

if __name__ == "__main__":
    sys.exit(0 if run(sys.argv[1] if len(sys.argv) > 1 else Path(__file__).resolve().parent.parent) else 1)
