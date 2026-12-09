import csv
import random
from datetime import datetime, timedelta

random.seed(42)

# 1. Create Dim_Vendor.csv
vendors = [
    ["V001", "Piedmont Textiles Corp", "Southeast", 14],
    ["V002", "Carolina Packaging & Box", "Southeast", 7],
    ["V003", "Midwest Metal Fasteners", "Midwest", 21],
    ["V004", "Pacific Rim Imports", "International", 45],
    ["V005", "Appalachian Ribbon & Trim", "Southeast", 10],
]

with open("Dim_Vendor.csv", "w", newline="") as f:
    writer = csv.writer(f)
    writer.writerow(["Vendor_ID", "Vendor_Name", "Region", "Quoted_Lead_Time_Days"])
    writer.writerows(vendors)

# 2. Create Dim_Product.csv
products = [
    ["SKU-101", "Regalia Gown Fabric - Matte Black", "Raw Materials", 500, 12.50],
    ["SKU-102", "Satin Stole Blank - Gold", "Raw Materials", 300, 6.75],
    ["SKU-103", "Mortarboard Cap Base", "Components", 800, 3.20],
    ["SKU-104", "Custom Tassel Year Charm", "Hardware", 1200, 0.85],
    ["SKU-105", "Corrugated Shipping Carton 24x18", "Packaging", 1000, 1.45],
]

with open("Dim_Product.csv", "w", newline="") as f:
    writer = csv.writer(f)
    writer.writerow(["SKU_ID", "Product_Name", "Category", "Safety_Stock_Target", "Unit_Cost"])
    writer.writerows(products)

# 3. Create Fact_PurchaseOrders.csv (500 realistic POs)
start_date = datetime(2025, 1, 1)
with open("Fact_PurchaseOrders.csv", "w", newline="") as f:
    writer = csv.writer(f)
    writer.writerow([
        "PO_ID", "Order_Date", "Promised_Date", "Actual_Receipt_Date",
        "SKU_ID", "Vendor_ID", "Qty_Ordered", "Qty_Received", "Unit_Cost"
    ])
    for i in range(1, 501):
        vendor = random.choice(vendors)
        product = random.choice(products)
        order_dt = start_date + timedelta(days=random.randint(0, 650))
        quoted_days = vendor[3]
        promised_dt = order_dt + timedelta(days=quoted_days)
        
        # Simulate realistic late deliveries and occasional short shipments
        variance = random.choices([-2, 0, 1, 3, 7, 14], weights=[10, 45, 20, 12, 8, 5])[0]
        actual_dt = promised_dt + timedelta(days=variance)
        
        qty_ordered = random.choice([100, 250, 500, 1000])
        qty_received = qty_ordered if random.random() > 0.08 else int(qty_ordered * random.uniform(0.85, 0.98))
        
        writer.writerow([
            f"PO-{10000 + i}",
            order_dt.strftime("%Y-%m-%d"),
            promised_dt.strftime("%Y-%m-%d"),
            actual_dt.strftime("%Y-%m-%d"),
            product[0],
            vendor[0],
            qty_ordered,
            qty_received,
            product[4]
        ])

print("Done! Created Dim_Vendor.csv, Dim_Product.csv, and Fact_PurchaseOrders.csv")