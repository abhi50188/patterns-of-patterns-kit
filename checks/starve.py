"""starve.py: a step gets everything its home level handed it, or says so.

n = the cases: every input every level reads (from the shapes), plus one run of
each level with nothing taken away. One step = one case, in a throwaway copy of
the lane: run the whole lane once, take the one input away, run the level alone.
Pass = it stops by name, naming what's missing. Flag = a crash, or a stop naming
something else. The positive run passes only if the level proceeds (no stop), so
a step that always stops can't pass: it proceeds exactly when all its inputs are there.
Base case: no cases left -> STARVE ✓, or the list of flags.
"""
import shutil, subprocess, sys, tempfile
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import shapes

def sh(cmd, cwd):
    r = subprocess.run(cmd, shell=True, cwd=cwd, capture_output=True, text=True, timeout=300)
    return r.returncode, r.stdout + r.stderr

def fresh(lane, tmp):
    d = Path(tmp) / lane.name
    shutil.copytree(lane, d, ignore=shutil.ignore_patterns("__pycache__", ".*.json", "summary.txt"))
    return d

def run(root):
    flags, n = [], 0
    for lane in shapes.lanes(root):
        s = shapes.read(lane)
        with tempfile.TemporaryDirectory() as tmp:
            d = fresh(lane, tmp)
            code, out = sh(s["full"], d)
            n += 1
            if code != 0 or s["base"] not in out:
                flags.append(f"{s['name']}: the whole lane didn't reach its base case")
                continue
            snapshot = {p.name: p.read_bytes() for p in d.iterdir() if p.is_file()}
        for lv in s["levels"]:
            if not lv["run"]:
                continue
            cases = [(g["file"], g["stop"]) for g in lv["gets"]] + [(None, None)]
            for gone, stop in cases:
                n += 1
                with tempfile.TemporaryDirectory() as tmp:
                    d = Path(tmp) / lane.name
                    shutil.copytree(lane, d, ignore=shutil.ignore_patterns("__pycache__"))
                    for name, data in snapshot.items():
                        (d / name).write_bytes(data)
                    if gone:
                        (d / gone).unlink(missing_ok=True)
                    code, out = sh(lv["run"], d)
                label = f"{s['name']}/{lv['name']} without {gone}" if gone else f"{s['name']}/{lv['name']} with everything"
                if gone:
                    ok = "Traceback" not in out and "STOP:" in out and (stop or "") in out
                    why = "crashed" if "Traceback" in out else "stopped, but not naming what's missing" if "STOP:" in out else "ran on without it"
                else:
                    ok = code == 0 and "STOP:" not in out and "Traceback" not in out
                    why = "stopped or crashed with every input there"
                print(f"  {'pass' if ok else 'FLAG'}  {label}" + ("" if ok else f": {why}"))
                if not ok:
                    flags.append(label)
    print(f"STARVE ✓ ({n} cases)" if not flags else f"STARVE ✗ ({len(flags)} of {n} cases flagged)")
    return not flags

if __name__ == "__main__":
    sys.exit(0 if run(sys.argv[1] if len(sys.argv) > 1 else Path(__file__).resolve().parent.parent) else 1)
