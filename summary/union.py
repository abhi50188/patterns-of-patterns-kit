"""union.py: the combine level. Combines the rows into one total per group, by the rules read."""
import json, sys
import files
if not files.READ.exists():
    sys.exit("STOP: no rules file. Run read.py (the read level) first.")
if not files.BROUGHT.exists():
    sys.exit("STOP: no data file. Run bring.py first.")
rules, rows = json.loads(files.READ.read_text()), json.loads(files.BROUGHT.read_text())
key, total = rules["group by"], {}
for r in rows:
    total[r[key]] = total.get(r[key], 0) + float(r["value"])
order = sorted(total.items(), key=lambda kv: -kv[1]) if rules.get("order") == "largest first" else sorted(total.items())
files.UNION.write_text(json.dumps(order))
print(f"UNION: {len(rows)} rows into {len(order)} groups")
