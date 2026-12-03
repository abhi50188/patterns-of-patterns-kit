"""structure.py: the codebase still reduces.

Each design here is a recursion in which each level depends only on the one below,
so the scripts' dependencies (which script imports which) should run one way. As a
matrix, that's one that can be ordered triangular, with every eigenvalue zero; in
graph terms, no loop. And each lane should be one connected piece: the Laplacian of
its dependency graph has exactly one zero eigenvalue, which is the same as one
component. These are the same two tests the TJ++ Logic Engine runs on an argument.
n = the lanes. One step = lane L: build its graph from the imports, test both.
Base case: none left -> STRUCTURE ✓, or the loops and loose pieces found.
"""
import ast, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import shapes

def graph(lane):
    mods = {f.stem: f for f in lane.glob("*.py")}
    edges = {m: set() for m in mods}
    for m, f in mods.items():
        for node in ast.walk(ast.parse(f.read_text())):
            names = [a.name for a in node.names] if isinstance(node, ast.Import) else [node.module] if isinstance(node, ast.ImportFrom) and node.module else []
            edges[m] |= {x.split(".")[0] for x in names if x.split(".")[0] in mods and x.split(".")[0] != m}
    return edges

def loop(edges):
    """The scripts that sit on a loop: each one can reach itself by following its dependencies.
    No such script means the matrix can be ordered triangular (every eigenvalue zero)."""
    def reach(m):
        seen, stack = set(), list(edges[m])
        while stack:
            x = stack.pop()
            if x not in seen:
                seen.add(x); stack += edges[x]
        return seen
    return sorted(m for m in edges if m in reach(m))

def pieces(edges):
    seen, count = set(), 0
    und = {m: set() for m in edges}
    for m, d in edges.items():
        for x in d:
            und[m].add(x); und[x].add(m)
    for m in und:
        if m in seen:
            continue
        count += 1; stack = [m]
        while stack:
            x = stack.pop()
            if x not in seen:
                seen.add(x); stack += und[x]
    return count

def run(root):
    flags = []
    for lane in shapes.lanes(root):
        e = graph(lane)
        cyc, k = loop(e), pieces(e)
        print(f"  {lane.name}: {len(e)} scripts · " + ("triangular ✓ (every eigenvalue 0)" if not cyc else "LOOP: " + ", ".join(cyc)) +
              " · " + ("one piece ✓ (Laplacian: one zero)" if k == 1 else f"{k} pieces (Laplacian: {k} zeros)"))
        if cyc:
            flags.append(f"{lane.name}: loop")
        if k != 1:
            flags.append(f"{lane.name}: {k} pieces")
    print("STRUCTURE ✓" if not flags else f"STRUCTURE ✗ ({'; '.join(flags)})")
    return not flags

if __name__ == "__main__":
    sys.exit(0 if run(sys.argv[1] if len(sys.argv) > 1 else Path(__file__).resolve().parent.parent) else 1)
