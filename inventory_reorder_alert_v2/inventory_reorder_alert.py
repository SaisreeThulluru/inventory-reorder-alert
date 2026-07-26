import csv

INPUT_FILE = "stock.csv"
OUTPUT_FILE = "restock_report.csv"

restock_items = []

try:
    with open(INPUT_FILE, mode="r", newline="", encoding="utf-8") as file:
        reader = csv.DictReader(file)

        for row in reader:
            try:
                item = row["Item Name"].strip()
                quantity = int(row["Current Quantity"])
                threshold = int(row["Reorder Threshold"])

                if threshold <= 0:
                    continue

                if quantity < threshold:
                    if quantity < threshold * 0.25:
                        priority = "Critical"
                    else:
                        priority = "Low"

                    reorder_qty = (threshold * 2) - quantity

                    restock_items.append({
                        "Item Name": item,
                        "Current Quantity": quantity,
                        "Threshold": threshold,
                        "Priority": priority,
                        "Suggested Reorder": reorder_qty
                    })

            except (ValueError, KeyError):
                print(f"Skipping malformed row: {row}")

except FileNotFoundError:
    print(f"Error: '{INPUT_FILE}' not found.")
    exit()

print("\n========== RESTOCK REPORT ==========\n")

if restock_items:
    for item in restock_items:
        print(f"Item: {item['Item Name']}")
        print(f"Current Stock : {item['Current Quantity']}")
        print(f"Threshold     : {item['Threshold']}")
        print(f"Priority      : {item['Priority']}")
        print(f"Reorder Qty   : {item['Suggested Reorder']}")
        print("-" * 40)
else:
    print("All inventory levels are healthy.")

# Export CSV report
with open(OUTPUT_FILE, mode="w", newline="", encoding="utf-8") as file:
    fieldnames = [
        "Item Name",
        "Current Quantity",
        "Threshold",
        "Priority",
        "Suggested Reorder"
    ]

    writer = csv.DictWriter(file, fieldnames=fieldnames)
    writer.writeheader()
    writer.writerows(restock_items)

print(f"\nCSV report saved as '{OUTPUT_FILE}'")

# Simulated Email Alert
print("\n========== EMAIL ALERT ==========\n")
print("Subject: Inventory Restock Alert\n")

if restock_items:
    print("The following inventory items require restocking:\n")
    for item in restock_items:
        print(f"- {item['Item Name']} ({item['Priority']})")
        print(f"  Current: {item['Current Quantity']}")
        print(f"  Threshold: {item['Threshold']}")
        print(f"  Suggested Reorder: {item['Suggested Reorder']}\n")
else:
    print("No items require restocking today.")
