"""Run the whole analytics pipeline end to end.

    python run_pipeline.py            # clean -> star schema -> analysis -> SQL check
    python run_pipeline.py --no-sql   # skip the SQL demo

Outputs: data/interim, data/processed, reports/tables, reports/figures
"""
import subprocess
import sys
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parent
STEPS = [
    ("1/4  Clean & validate raw data", ROOT / "src" / "01_clean_data.py"),
    ("2/4  Build star schema (fact + dimensions, RFM, ABC)", ROOT / "src" / "02_build_model.py"),
    ("3/4  Analysis, statistics, forecast, charts", ROOT / "src" / "03_analysis.py"),
    ("4/4  Run 25 SQL queries on SQLite", ROOT / "sql" / "run_sql_demo.py"),
]


def main() -> int:
    steps = STEPS[:-1] if "--no-sql" in sys.argv else STEPS
    for label, script in steps:
        print(f"\n=== {label} ===", flush=True)
        t0 = time.time()
        # quiet the verbose step output; show it only if the step fails
        res = subprocess.run([sys.executable, str(script)], cwd=ROOT, capture_output=True, text=True)
        if res.returncode != 0:
            print(res.stdout[-2000:], res.stderr[-4000:], sep="\n")
            print(f"FAILED: {script.name}")
            return res.returncode
        print(f"ok  ({time.time() - t0:.1f}s)")
    print("\nPipeline finished. Open powerbi/SalesAnalytics.pbip next (see docs/06_power_bi_guide.md).")
    return 0


if __name__ == "__main__":
    sys.exit(main())
