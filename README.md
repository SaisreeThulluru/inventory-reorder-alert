# Inventory Reorder Alert

A lightweight Python utility that reads a stock CSV file, checks each item's quantity against its reorder threshold, and flags items that need restocking.

## Features
- **Low‑stock detection** – items where `quantity < threshold` are flagged.
- **Priority levels** – `Critical` (stock < 25 % of threshold) and `Low` (stock < threshold but ≥ 25 %).
- **Reorder suggestion** – computes how many units to order to reach **2 × threshold**.
- **Outputs**
  - Console summary report.
  - Email‑style message printed to stdout.
  - CSV report (`restock_report.csv`).
- **Robustness** – skips malformed rows with a warning; aborts cleanly if the input file is missing.

## Directory Structure
```
inventory-reorder-alert/
├─ inventory_reorder_alert_v2/   # Main implementation
│   ├─ inventory_reorder_alert.py   # Script
│   ├─ large_stock.csv              # Sample larger dataset
│   ├─ stock.csv                    # Small sample dataset
│   └─ .gitignore                   # Git ignore file
├─ README.md                       # This file (project overview)
└─ LICENSE                         # MIT license
```

## Quick Start
```bash
# Clone the repo (once pushed)
git clone https://github.com/SaisreeThulluru/inventory-reorder-alert.git
cd inventory-reorder-alert/inventory_reorder_alert_v2

# Run with the sample small CSV
python inventory_reorder_alert.py stock.csv

# Or run with the larger CSV
python inventory_reorder_alert.py large_stock.csv
```

## Usage
```bash
python inventory_reorder_alert.py <input_csv> [output_csv]
```
- `input_csv` – path to your stock CSV (default column names: `Item Name`, `Current Quantity`, `Reorder Threshold`).
- `output_csv` – optional name for the generated report (defaults to `restock_report.csv`).

## Reflection & Future Improvements
- Schedule the script to run automatically each morning (e.g., Windows Task Scheduler or cron).
- Integrate with supplier APIs to place orders programmatically.
- Store historical stock data and apply trend analysis for predictive reordering.
- Add real email sending via SMTP or a service like SendGrid.

---
*Generated with Antigravity AI assistant.*
