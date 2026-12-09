\# Inventory \& Lead-Time Variance Dashboard (`PL-300` Capstone)



A Star-Schema Power BI business intelligence model and executive dashboard tracking \*\*On-Time In-Full (OTIF %)\*\*, \*\*Actual vs. Quoted Supplier Lead-Time Variance\*\*, and \*\*Purchase Order Spend\*\* across a multi-vendor manufacturing supply chain.



\---



\## Business Problem \& Objectives

Material planners and procurement teams rely on accurate supplier lead times and delivery performance to prevent line stoppages and avoid costly expedited freight. This dashboard replaces manual spreadsheet tracking with an automated Power BI model that:

\* Monitors overall \*\*OTIF %\*\* against target thresholds.

\* Identifies vendors and SKU categories driving positive lead-time variance (late deliveries).

\* Tracks cumulative \*\*YTD Purchase Order Spend\*\* using dedicated Time Intelligence DAX measures.



\---



\## Data Model (Star Schema)

The semantic model follows Power BI best practices with a central fact table filtered by four single-direction (`1:\\\*`) dimension tables:



\* \*\*`Fact\\\_PurchaseOrders`\*\* — 500 synthetic purchase order records (`PO\\\_ID`, `Order\\\_Date`, `Promised\\\_Date`, `Actual\\\_Receipt\\\_Date`, `SKU\\\_ID`, `Vendor\\\_ID`, `Qty\\\_Ordered`, `Qty\\\_Received`, `Unit\\\_Cost`).

\* \*\*`Dim\\\_Date`\*\* — Dedicated DAX calendar table marked as a Date Table for Time Intelligence calculations.

\* \*\*`Dim\\\_Vendor`\*\* — Supplier master data (`Vendor\\\_ID`, `Vendor\\\_Name`, `Region`, `Quoted\\\_Lead\\\_Time\\\_Days`).

\* \*\*`Dim\\\_Product`\*\* — SKU catalog (`SKU\\\_ID`, `Product\\\_Name`, `Category`, `Safety\\\_Stock\\\_Target`, `Unit\\\_Cost`).



\---



\## Key DAX Measures

```dax

Total Spend = 

SUMX(

\&#x20;   Fact\\\_PurchaseOrders,

\&#x20;   Fact\\\_PurchaseOrders\\\[Qty\\\_Received] \\\* Fact\\\_PurchaseOrders\\\[Unit\\\_Cost]

)



Actual Lead Time (Days) = 

AVERAGEX(

\&#x20;   Fact\\\_PurchaseOrders,

\&#x20;   DATEDIFF(Fact\\\_PurchaseOrders\\\[Order\\\_Date], Fact\\\_PurchaseOrders\\\[Actual\\\_Receipt\\\_Date], DAY)

)



Lead Time Variance (Days) = 

AVERAGEX(

\&#x20;   Fact\\\_PurchaseOrders,

\&#x20;   DATEDIFF(Fact\\\_PurchaseOrders\\\[Promised\\\_Date], Fact\\\_PurchaseOrders\\\[Actual\\\_Receipt\\\_Date], DAY)

)



OTIF % = 

DIVIDE(

\&#x20;   CALCULATE(

\&#x20;       COUNTROWS(Fact\\\_PurchaseOrders),

\&#x20;       Fact\\\_PurchaseOrders\\\[Actual\\\_Receipt\\\_Date] <= Fact\\\_PurchaseOrders\\\[Promised\\\_Date],

\&#x20;       Fact\\\_PurchaseOrders\\\[Qty\\\_Received] >= Fact\\\_PurchaseOrders\\\[Qty\\\_Ordered]

\&#x20;   ),

\&#x20;   COUNTROWS(Fact\\\_PurchaseOrders),

\&#x20;   0

)


