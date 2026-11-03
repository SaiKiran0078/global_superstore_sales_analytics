# Contributing

Thanks for your interest in this project!

## Setup
```bash
python -m venv .venv && source .venv/bin/activate   # Windows: .venv\Scripts\activate
pip install -r requirements.txt
python run_pipeline.py
```

## Guidelines
- Keep `data/raw/` untouched; all changes to data flow through `src/`.
- After changing analysis code, rerun the pipeline and confirm the smoke-test KPIs in `docs/06_power_bi_guide.md`.
- Power BI is stored as a PBIP project (text files). Commit the changed `.tmdl` / `.json` files, never `cache.abf` or `localSettings.json` (already git-ignored).
- If a report page changes, re-export the PDF from Power BI Desktop and refresh the images in `reports/powerbi-pages/`.
- Use clear commit messages, e.g. `feat: add customer churn page`, `fix: correct margin DAX`, `docs: update README`.

## Reporting issues
Use the issue templates in `.github/ISSUE_TEMPLATE`.
