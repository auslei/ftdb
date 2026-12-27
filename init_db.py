"""Create ftdb.sqlite from schema.sql. Safe to run again: it keeps existing data."""
import sqlite3
from pathlib import Path

here = Path(__file__).parent
con = sqlite3.connect(here / "ftdb.sqlite")
con.executescript((here / "schema.sql").read_text())
con.close()
print("ftdb.sqlite is ready")
