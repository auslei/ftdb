"""Build ftdb.sqlite and load data/brokers.csv.

Safe to run again: it updates the brokers and keeps your requests.
"""
import csv
import sqlite3
from pathlib import Path

here = Path(__file__).parent

con = sqlite3.connect(here / "ftdb.sqlite")
con.executescript((here / "schema.sql").read_text(encoding="utf-8"))

with open(here / "data" / "brokers.csv", newline="", encoding="utf-8") as f:
    reader = csv.DictReader(f)
    cols = reader.fieldnames
    rows = [{k: v or None for k, v in row.items()} for row in reader]

updates = ", ".join(f"{c} = excluded.{c}" for c in cols if c not in ("name", "market"))
con.executemany(
    f"INSERT INTO brokers ({', '.join(cols)}) VALUES ({', '.join(':' + c for c in cols)}) "
    f"ON CONFLICT (name, market) DO UPDATE SET {updates}",
    rows,
)
con.commit()

for market, count in con.execute("SELECT market, COUNT(*) FROM brokers GROUP BY market"):
    print(f"{market}: {count} brokers")
con.close()
