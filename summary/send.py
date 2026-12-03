"""send.py: the last level. Writes summary.txt from the combined totals."""
import json, sys
import files
if not files.UNION.exists():
    sys.exit("STOP: no combined summary. Run union.py first.")
order = json.loads(files.UNION.read_text())
files.OUT.write_text("".join(f"{g}: {v:g}\n" for g, v in order))
print(f"BASE CASE ✓ summary.txt written, {len(order)} groups")
