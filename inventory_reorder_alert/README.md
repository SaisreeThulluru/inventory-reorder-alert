# Inventory Reorder Alert

## Description
A small Python utility that reads a stock CSV file, checks each item's current quantity against its reorder threshold, and flags items that need restocking.

- **Low‑stock detection** – flags items where `quantity < threshold`.
- **Priority levels** – `Critical` (stock < 25 % of threshold) and `Low` (stock < threshold but ≥ 25 %).
- **Reorder suggestion** – calculates how many units to order to bring stock up to **2 × threshold**.
- **Outputs**
  - Console summary report
  - Email‑style message printed to stdout (subject + body)
  - CSV file `restock_report.csv` (or a name you provide) containing the flagged items.
- **Edge‑case handling** – malformed rows are skipped with a warning; missing file aborts with a clear error.

## Files
- `restock_report.py` – the main script (already executable).
- `inventory.csv` – a sample input file.
- `restock_report.csv` – generated after running the script.
- `README.md` – this documentation.

## Quick Start
```bash
# Clone / copy the folder (already available in the scratch directory)
cd inventory_reorder_alert
python restock_report.py inventory.csv            # writes restock_report.csv
python restock_report.py inventory.csv out.csv    # custom output name
```

## Approach Summary (2‑4 lines)
The script loads the CSV into a list of dictionaries, classifies each item based on its stock level, suggests a reorder quantity to reach double the threshold, and writes a detailed CSV report. It gracefully skips rows with missing or non‑numeric values and provides a clear reflection note for future improvements.

## Reflection Note
With more time I would:
1. Schedule the script to run automatically each morning (e.g., Windows Task Scheduler or cron).
2. Integrate with supplier APIs to place orders programmatically.
3. Store historical stock data and use trend analysis to predict future reorder points.
4. Add an option to send the generated email body via an actual SMTP service.
