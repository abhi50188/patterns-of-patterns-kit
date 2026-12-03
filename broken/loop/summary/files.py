"""files.py: the summary lane's file names, in one place. Every level imports it."""
from pathlib import Path
HERE = Path(__file__).resolve().parent
DATA, RULES = HERE / "data.csv", HERE / "rules.md"
BROUGHT, READ, UNION, OUT = HERE / ".summary_data.json", HERE / ".summary_rules.json", HERE / ".summary_union.json", HERE / "summary.txt"

def finished():
    """The break: the shared names now reach back to the last level, which depends on them."""
    import send
    return send
