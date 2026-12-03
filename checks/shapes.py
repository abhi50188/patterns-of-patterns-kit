"""shapes.py: reads each lane's shape.txt. Shared by the three clean checks."""
import re
from pathlib import Path

def lanes(root):
    """Every folder under root with a shape.txt is a lane."""
    return sorted(p.parent for p in Path(root).glob("*/shape.txt"))

def read(lane):
    """A lane's shape: its base-case text, its full run, and its levels (outermost first)."""
    s = {"name": lane.name, "dir": lane, "base": None, "full": None, "levels": []}
    for line in (lane / "shape.txt").read_text().splitlines():
        line = line.strip()
        if not line or line.startswith("#"):
            continue
        if line.startswith("base:"):
            s["base"] = line[5:].strip(); continue
        if line.startswith("full:"):
            s["full"] = line[5:].strip(); continue
        parts = [x.strip() for x in line.split(" | ")]
        lv = {"name": parts[0], "script": parts[1], "gets": [], "run": None}
        for p in parts[2:]:
            if p.startswith("run:"):
                lv["run"] = p[4:].strip()
            else:
                for g in p.split(";"):
                    m = re.search(r'gets (\S+) from (\S+)(?:.*?stop "([^"]+)")?', g)
                    if m:
                        lv["gets"].append({"file": m.group(1), "from": m.group(2), "stop": m.group(3)})
                    else:
                        m = re.search(r'stop "([^"]+)"', g)
                        if m and lv["gets"]:
                            lv["gets"][-1]["stop"] = m.group(1)
        s["levels"].append(lv)
    return s
