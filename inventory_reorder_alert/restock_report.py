import csv
import sys
from pathlib import Path
from typing import List, Dict


def read_stock_csv(csv_path: Path) -> List[Dict[str, str]]:
    """Read the stock CSV file and return a list of dictionaries.
    Expected columns: name, quantity, threshold (case‑insensitive).
    Rows with missing or malformed data are skipped with a warning.
    """
    items = []
    with csv_path.open(newline="", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        for line_num, row in enumerate(reader, start=2):  # header is line 1
            try:
                name = row.get('name') or row.get('item name') or row.get('Item')
                quantity = int(row.get('quantity') or row.get('current quantity'))
                threshold = int(row.get('threshold') or row.get('reorder threshold'))
                if not name:
                    raise ValueError('missing name')
                items.append({
                    'name': name.strip(),
                    'quantity': quantity,
                    'threshold': threshold,
                })
            except Exception as e:
                print(f"Warning: Skipping malformed row {line_num}: {e}", file=sys.stderr)
    return items


def classify_item(item: Dict[str, int]) -> str:
    """Return 'Critical', 'Low', or '' based on stock level.
    Critical: quantity < 25% of threshold.
    Low: quantity < threshold but >= 25% of threshold.
    """
    qty = item['quantity']
    thr = item['threshold']
    if qty < thr:
        if qty < 0.25 * thr:
            return 'Critical'
        else:
            return 'Low'
    return ''


def suggest_reorder(item: Dict[str, int]) -> int:
    """Suggest a reorder quantity to bring stock up to 2× threshold.
    Returns the number of units to order (minimum 0).
    """
    target = item['threshold'] * 2
    needed = max(0, target - item['quantity'])
    return needed


def generate_report(items: List[Dict[str, int]]) -> List[Dict[str, str]]:
    """Create a list of flagged items with classification and reorder suggestion."""
    report = []
    for itm in items:
        level = classify_item(itm)
        if level:
            reorder_qty = suggest_reorder(itm)
            report.append({
                'name': itm['name'],
                'quantity': str(itm['quantity']),
                'threshold': str(itm['threshold']),
                'level': level,
                'reorder_quantity': str(reorder_qty)
            })
    return report


def print_console_report(report: List[Dict[str, str]]):
    if not report:
        print('All items are sufficiently stocked.')
        return
    print('Restock Needed Report')
    print('-' * 30)
    for r in report:
        print(f"Item: {r['name']}")
        print(f"  Current Qty: {r['quantity']}")
        print(f"  Threshold:   {r['threshold']}")
        print(f"  Level:       {r['level']}")
        print(f"  Suggest Order: {r['reorder_quantity']} units")
        print()


def write_csv_report(report: List[Dict[str, str]], out_path: Path):
    fieldnames = ['name', 'quantity', 'threshold', 'level', 'reorder_quantity']
    with out_path.open('w', newline='', encoding='utf-8') as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()
        for row in report:
            writer.writerow(row)


def format_email(report: List[Dict[str, str]]) -> str:
    subject = 'Restock Alert - Items Need Reordering'
    lines = [subject, '', 'Dear Warehouse Team,', '', 'The following items require attention:', '']
    for r in report:
        lines.append(
            f"- {r['name']}: {r['quantity']} in stock (threshold {r['threshold']}), "
            f"{r['level']} level, suggest ordering {r['reorder_quantity']} units."
        )
    lines.extend(['', 'Please process these items at the earliest convenience.', '', 'Best regards,', 'Inventory Automation'])
    return '\n'.join(lines)


def main(csv_file: str, out_csv: str = 'restock_report.csv'):
    csv_path = Path(csv_file)
    if not csv_path.is_file():
        print(f'Error: {csv_file} not found.', file=sys.stderr)
        sys.exit(1)
    items = read_stock_csv(csv_path)
    report = generate_report(items)
    print_console_report(report)
    # Email‑style output
    email_body = format_email(report)
    print('\n' + '=' * 40 + '\n')
    print(email_body)
    # Write CSV report
    write_csv_report(report, Path(out_csv))
    # Reflection note
    print('\n' + '-' * 30)
    print('Reflection:')
    print('With more time I would schedule this script via a daily task, integrate supplier APIs to auto-place orders, and add historical trend analysis to predict future stock needs.')


if __name__ == '__main__':
    # Simple CLI: python restock_report.py inventory.csv [output.csv]
    if len(sys.argv) < 2:
        print('Usage: python restock_report.py <input_csv> [output_csv]', file=sys.stderr)
        sys.exit(1)
    input_csv = sys.argv[1]
    output_csv = sys.argv[2] if len(sys.argv) > 2 else 'restock_report.csv'
    main(input_csv, output_csv)
