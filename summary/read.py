"""read.py: the read level. Reads rules.md just before combining, writes .summary_rules.json."""
import json, sys
import files
if not files.BROUGHT.exists():
    sys.exit("STOP: no data file. Run bring.py first.")
if not files.RULES.exists():
    sys.exit("STOP: no rules.md to read.")
rules = dict(l.split(":", 1) for l in files.RULES.read_text().splitlines() if ":" in l and not l.startswith("#"))
files.READ.write_text(json.dumps({k.strip(): v.strip() for k, v in rules.items()}))
print(f"READ: {len(rules)} rules")
