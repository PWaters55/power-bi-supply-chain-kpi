# Inventory & Lead-Time Variance Dashboard (PL-300 Capstone)

A Star-Schema Power BI business intelligence model and executive dashboard tracking **On-Time In-Full (OTIF %)**, **Actual vs. Quoted Supplier Lead-Time Variance**, and **Purchase Order Spend** across a multi-vendor manufacturing supply chain.

---

## Business Problem & Objectives
Material planners and procurement teams rely on accurate supplier lead times and delivery performance to prevent line stoppages and avoid costly expedited freight. This dashboard replaces manual spreadsheet tracking with an automated Power BI model that:
* Monitors overall **OTIF %** against target thresholds.
* Identifies vendors and SKU categories driving positive lead-time variance (late deliveries).
* Tracks cumulative **YTD Purchase Order Spend** using dedicated Time Intelligence DAX measures.

---

## Data Model (Star Schema)
The semantic model follows Power BI best practices with a central fact table filtered by four single-direction (`1:*`) dimension tables:

* **Fact_PurchaseOrders** — 500 synthetic purchase order records (`PO_ID`, `Order_Date`, `Promised_Date`, `Actual_Receipt_Date`, `SKU_ID`, `Vendor_ID`, `Qty_Ordered`, `Qty_Received`, `Unit_Cost`).
* **Dim_Date** — Dedicated DAX calendar table marked as a Date Table for Time Intelligence calculations.
* **Dim_Vendor** — Supplier master data (`Vendor_ID`, `Vendor_Name`, `Region`, `Quoted_Lead_Time_Days`).
* **Dim_Product** — SKU catalog (`SKU_ID`, `Product_Name`, `Category`, `Safety_Stock_Target`, `Unit_Cost`).

---

## Key DAX Measures

    Total Spend = 
    SUMX(
        Fact_PurchaseOrders,
        Fact_PurchaseOrders[Qty_Received] * Fact_PurchaseOrders[Unit_Cost]
    )

    Actual Lead Time (Days) = 
    AVERAGEX(
        Fact_PurchaseOrders,
        DATEDIFF(Fact_PurchaseOrders[Order_Date], Fact_PurchaseOrders[Actual_Receipt_Date], DAY)
    )

    Lead Time Variance (Days) = 
    AVERAGEX(
        Fact_PurchaseOrders,
        DATEDIFF(Fact_PurchaseOrders[Promised_Date], Fact_PurchaseOrders[Actual_Receipt_Date], DAY)
    )

    OTIF % = 
    DIVIDE(
        CALCULATE(
            COUNTROWS(Fact_PurchaseOrders),
            Fact_PurchaseOrders[Actual_Receipt_Date] <= Fact_PurchaseOrders[Promised_Date],
            Fact_PurchaseOrders[Qty_Received] >= Fact_PurchaseOrders[Qty_Ordered]
        ),
        COUNTROWS(Fact_PurchaseOrders),
        0
    )

---

## Repository Contents
* `Inventory_LeadTime_Dashboard.pbix` — Power BI Desktop report file (WIP).
* `data/` — Synthetic CSV datasets generated for modeling and testing.
* `scripts/make_data.py` — Python script used to generate the synthetic ERP purchase order and master data tables.
* `images/` — Dashboard and Star-Schema screenshots *(coming upon visual layout completion)*.

---

## How to Run Locally
1. Clone or download this repository.
2. Open `Inventory_LeadTime_Dashboard.pbix` in **Power BI Desktop**.
3. If prompted to refresh data paths, update the CSV source paths under **Transform data -> Data source settings** to point to your local `data/` folder.
