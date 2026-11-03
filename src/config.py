"""Central configuration: paths and analysis constants."""
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
RAW_FILE = ROOT / "data" / "raw" / "global_superstore_orders_raw.tsv"
INTERIM_DIR = ROOT / "data" / "interim"
PROCESSED_DIR = ROOT / "data" / "processed"
TABLES_DIR = ROOT / "reports" / "tables"
FIGURES_DIR = ROOT / "reports" / "figures"
DOCS_DIR = ROOT / "docs"

for _d in (INTERIM_DIR, PROCESSED_DIR, TABLES_DIR, FIGURES_DIR):
    _d.mkdir(parents=True, exist_ok=True)

CLEAN_FILE = INTERIM_DIR / "orders_clean.csv"

# Business-rule constants
DISCOUNT_BINS = [-0.001, 0.0, 0.20, 0.40, 0.60, 1.0]
DISCOUNT_LABELS = ["No discount", "1-20%", "21-40%", "41-60%", ">60%"]
PRIORITY_ORDER = ["Critical", "High", "Medium", "Low"]
SHIP_MODE_ORDER = ["Same Day", "First Class", "Second Class", "Standard Class"]
ABC_A, ABC_B = 0.80, 0.95          # cumulative-sales cut-offs for ABC classification

# Brand palette (used for all static charts, mirrors the Power BI theme)
PALETTE = {
    "navy": "#0B2545", "teal": "#13A89E", "amber": "#F5A623", "coral": "#E4572E",
    "blue": "#3E7CB1", "slate": "#5C6B7A", "light": "#F4F6F9", "green": "#4CAF7A",
}
