"""Load the CSVs into a SQLite database so sql/02_analysis.sql can be run.

Usage:
    python scripts/load_to_db.py            # creates phonepe.db
    python scripts/load_to_db.py --run      # also runs and prints every analysis query
"""
import sqlite3
import sys
from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parent.parent
DB = ROOT / "phonepe.db"
TABLES = {
    "agg_trans": "aggregated_transaction",
    "agg_user": "aggregated_user",
    "agg_merchant": "aggregated_merchant",
    "map_trans": "map_transaction",
    "map_user": "map_user",
}

con = sqlite3.connect(DB)
for table in TABLES:
    con.execute(f"DROP TABLE IF EXISTS {table}")
con.executescript((ROOT / "sql" / "01_schema.sql").read_text(encoding="utf-8"))
for table, name in TABLES.items():
    df = pd.read_csv(ROOT / "data" / f"{name}.csv").rename(columns={"count": "txn_count"})
    df.to_sql(table, con, if_exists="append", index=False)
    print(f"{table}: {len(df):,} rows")
con.commit()

if "--run" in sys.argv:
    for query in (ROOT / "sql" / "02_analysis.sql").read_text(encoding="utf-8").split(";"):
        if "SELECT" in query:
            title = [line for line in query.splitlines() if line.startswith("-- Q")][0]
            print(f"\n{title[3:]}")
            print(pd.read_sql(query, con).round(2).to_string(index=False))
con.close()
