"""Build an in-memory SQLite database from data/processed/*.csv and run every analysis query.

Usage:  python sql/run_sql_demo.py            # prints all result sets
        python sql/run_sql_demo.py Q05 Q12    # only selected queries
Writes sqlite DB to data/processed/sales_analytics.db (git-ignored).
"""
import re
import sqlite3
import sys
from pathlib import Path
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
SQL_DIR, DATA = ROOT / "sql", ROOT / "data" / "processed"
DB = DATA / "sales_analytics.db"


def build_db() -> sqlite3.Connection:
    DB.unlink(missing_ok=True)
    con = sqlite3.connect(DB)
    con.executescript((SQL_DIR / "01_schema.sql").read_text())
    for t in ["dim_date", "dim_customer", "dim_product", "dim_geography", "fact_sales"]:
        pd.read_csv(DATA / f"{t}.csv").to_sql(t, con, if_exists="append", index=False)
    con.commit()
    return con


def queries():
    for f in sorted(SQL_DIR.glob("0[2-9]_*.sql")):
        for block in re.split(r"(?m)^-- name: ", f.read_text())[1:]:
            title, _, body = block.partition("\n")
            yield title.strip(), body.strip().rstrip(";")


def main(selected):
    con = build_db()
    pd.set_option("display.width", 200, "display.max_columns", 30)
    n = 0
    for title, sql in queries():
        if selected and not any(title.startswith(s) for s in selected):
            continue
        print(f"\n=== {title} ===")
        print(pd.read_sql_query(sql, con).to_string(index=False)); n += 1
    print(f"\n{n} queries executed successfully.")


if __name__ == "__main__":
    main(sys.argv[1:])
