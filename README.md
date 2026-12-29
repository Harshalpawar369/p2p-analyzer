# Procure-to-Pay Process Analyzer
Finds duplicate invoices, PO mismatches and late payments in **simulated** data.
The patterns were deliberately built into the data to demonstrate the analysis method.

## Run (Python 3)
    pip install openpyxl
    python generate_data.py
    python analysis.py
    python build_dashboard.py

## Files
- `queries.sql`: SQL analysis (SQLite)
- `dashboard.xlsx`: formula-based KPIs and charts
- `process.md`: current and proposed process
- `report.md`: findings and recommendations
