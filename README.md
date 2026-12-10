# Inventory & Lead-Time Variance Dashboard (PL-300 Capstone)

A Star-Schema Power BI business intelligence model and executive dashboard tracking **On-Time In-Full (OTIF %)**, **Actual vs. Quoted Supplier Lead-Time Variance**, and **Purchase Order Spend** across a multi-vendor manufacturing supply chain.

👉 **[View Portfolio Showcase on aguadome.us](https://aguadome.us)** | 📄 **[View Multi-Page Static PDF Report](./Supply_Chain_Performance_Report.pdf)**

---

## Business Problem & Objectives
Material planners and procurement teams rely on accurate supplier lead times and delivery performance to prevent line stoppages and avoid costly expedited freight. This dashboard replaces manual spreadsheet tracking with an automated Power BI model that:
* Monitors overall **OTIF %** against target thresholds.
* Identifies vendors and SKU categories driving positive lead-time variance (late deliveries).
* Tracks cumulative **Purchase Order Spend** and fulfillment metrics across domestic and international regions.

---

## Dashboard Showcase & Key Insights

### Executive Overview
![Executive Overview](images/executive_overview.png)

* **Overall Fulfillment Performance:** Across **$1.09M** in received purchase order spend, overall **OTIF %** is **51.40%** with an average **Lead Time Variance of +1.40 days** against quoted supplier timelines.
* **Category Performance:** **Raw Materials** and **Packaging** lead fulfillment reliability (~55%+ OTIF), while **Hardware** and **Components** trail below 47%, highlighting targeted supplier review opportunities.
* **International Lead-Time Exposure:** **Pacific Rim Imports** carries the longest quoted lead time (45 days), the lowest OTIF rate (**47.66%**), and the highest average delay (**+1.77 days**).

### Dynamic Vendor Drill-Through
Right-clicking any supplier row on the Executive Overview drills through to a dynamically titled purchase-order breakdown (`Vendor Performance Deep-Dive`) with conditional formatting isolating severe late deliveries:

![Vendor Drill-Through](images/vendor_drillthrough.png)

---

## Data Model (Star Schema)
![Data Model](images/data_model.png)

The semantic model follows Power BI best practices with a central fact table filtered by three single-direction (`1:*`) dimension tables and a dedicated measures table:

* **Fact_PurchaseOrders** — 500 synthetic purchase order records (`PO_ID`, `Order_Date`, `Promised_Date`, `Actual_Receipt_Date`, `SKU_ID`, `Vendor_ID`, `Qty_Ordered`, `Qty_Received`, `Unit_Cost`).
* **Dim_Date** — Dedicated DAX calendar table marked as a Date Table for Time Intelligence calculations.
* **Dim_Vendor** — Supplier master data (`Vendor_ID`, `Vendor_Name`, `Region`, `Quoted_Lead_Time_Days`).
* **Dim_Product** — SKU catalog (`SKU_ID`, `Product_Name`, `Category`, `Safety_Stock_Target`, `Unit_Cost`).
* **Key Measures** — Dedicated calculation table separating DAX measures from raw fact columns.

---

## Key DAX Measures
Full plain-text formulas are also available in [`dax/measures.dax`](dax/measures.dax).

```dax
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

Drillthrough Page Title = 
"Vendor Performance Deep-Dive: " & SELECTEDVALUE(Dim_Vendor[Vendor Name], "All Vendors")
```

---

## Repository Contents
* `Inventory_LeadTime_Dashboard.pbix` — Completed Power BI Desktop report and semantic model.
* `Supply_Chain_Performance_Report.pdf` — Static two-page PDF export of the Executive Overview and Vendor Drill-Through pages.
* `data/` — Synthetic CSV datasets generated for modeling and testing.
* `dax/measures.dax` — Plain-text documentation of all DAX measures.
* `scripts/make_data.py` — Python script used to generate the synthetic ERP purchase order and master data tables.
* `images/` — Dashboard and Star-Schema screenshots (`executive_overview.png`, `vendor_drillthrough.png`, `data_model.png`).

---

## How to Run Locally
1. Clone or download this repository.
2. Open `Inventory_LeadTime_Dashboard.pbix` in **Power BI Desktop**.
3. If prompted to refresh data paths, update the CSV source paths under **Transform data -> Data source settings** to point to your local `data/` folder.
