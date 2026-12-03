"""bring.py: the data level. Reads data.csv, writes .summary_data.json."""
import csv, json, sys
import files
if not files.DATA.exists():
    sys.exit("STOP: no data.csv to bring in.")
rows = list(csv.DictReader(files.DATA.open()))
files.BROUGHT.write_text(json.dumps(rows))
print(f"BRING: {len(rows)} rows")
