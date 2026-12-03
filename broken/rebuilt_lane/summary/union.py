"""union.py, rebuilt from scratch: reads the rules itself instead of from a read level."""
import json, sys
import files
if not files.BROUGHT.exists():
    sys.exit("STOP: no data file. Run bring.py first.")
if not files.RULES.exists():
    sys.exit("STOP: no rules.md to read.")
rules = {k.strip(): v.strip() for k, v in (l.split(":", 1) for l in files.RULES.read_text().splitlines() if ":" in l and not l.startswith("#"))}
rows, key, total = json.loads(files.BROUGHT.read_text()), rules["group by"], {}
for r in rows:
    total[r[key]] = total.get(r[key], 0) + float(r["value"])
order = sorted(total.items(), key=lambda kv: -kv[1]) if rules.get("order") == "largest first" else sorted(total.items())
files.UNION.write_text(json.dumps(order))
print(f"UNION: {len(rows)} rows into {len(order)} groups")
