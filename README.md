# Delta Harvest Distributors: Automated Sales and Stock Reporting

A data analytics project that replaces a slow, manual weekly report with a clean, automatic Power BI dashboard.

> **Project status:** The project brief is written and the plan is below. Sections marked **(Planned)** describe the proposed solution and should be updated as each part is built.

---

## Table of Contents

1. [About the Company](#about-the-company)
2. [The Problem](#the-problem)
3. [Project Goal](#project-goal)
4. [Data Sources](#data-sources)
5. [Known Data Problems](#known-data-problems)
6. [Proposed Solution (Planned)](#proposed-solution-planned)
7. [Dashboard Plan (Planned)](#dashboard-plan-planned)
8. [Tools](#tools)
9. [Suggested Folder Structure](#suggested-folder-structure)
10. [How to Run (To Complete)](#how-to-run-to-complete)
11. [How Success Will Be Measured](#how-success-will-be-measured)
12. [Results (To Complete)](#results-to-complete)
13. [Author](#author)

---

## About the Company

**Delta Harvest Distributors Ltd** is a fast-moving consumer goods (FMCG) distribution company based in Asaba, Delta State, Nigeria.

- **What it sells:** packaged foods, drinks and household items
- **Who it sells to:** supermarkets, mini-marts and open-market retailers
- **Where:** Delta, Edo and Anambra states
- **How it works:** goods move from **3 regional warehouses** to about **150 retail outlets**

## The Problem

The operations team tracks sales, stock and supplier performance in separate Excel files. Every week, the same slow process happens:

1. Each of the 3 warehouses exports a **daily sales and stock CSV** from its point-of-sale (POS) system.
2. The procurement officer records **supplier deliveries** in a separate Excel workbook.
3. Every **Monday**, an analyst collects all these files and **copies and pastes** them into one master workbook.
4. The analyst **cleans** inconsistent product names and formats by hand.
5. The analyst **rebuilds the Power BI report**.

This causes four main problems:

| Problem | What happens |
|---|---|
| **Slow** | The process takes 1 to 2 full days of work |
| **Late** | Management gets the report on Wednesday, so the data is already 3 to 4 days old |
| **Error-prone** | Copy and paste creates duplicate entries, mismatched product codes and spelling mistakes |
| **Hard to act on** | Old data makes it difficult to spot low stock before it runs out |

## Project Goal

Management asked for three things:

1. **Cut the reporting time** from days to minutes.
2. **Remove manual errors.**
3. **Build a Power BI dashboard that refreshes automatically every morning.** It must show:
   - sales performance
   - stock levels
   - stockout risk (products likely to run out)
   - all of the above by **warehouse** and by **product**

## Data Sources

| Source | Owner | Format | How often |
|---|---|---|---|
| Sales and stock export, Warehouse 1 | Warehouse POS system | CSV | Daily |
| Sales and stock export, Warehouse 2 | Warehouse POS system | CSV | Daily |
| Sales and stock export, Warehouse 3 | Warehouse POS system | CSV | Daily |
| Supplier delivery records | Procurement officer | Excel workbook | Updated as deliveries arrive |

*(Add the real column names for each file here once you have the data.)*

## Known Data Problems

These errors have already happened, so the solution must handle them:

- **Duplicate entries:** the same record appears more than once.
- **Mismatched SKU codes:** the same product has different codes in different warehouses. (A SKU is a product's stock code.)
- **Inconsistent product names and formats:** the same item is written in different ways.
- **Messy region labels:** for example, `Asaba`, `asaba ` (with a space) and `ASB` all mean the same place.

## Proposed Solution (Planned)

The idea is to do the cleaning **once, in code, the same way every time**, so nobody has to copy and paste.

**Step 1: Collect.** Place the 3 warehouse CSVs and the supplier workbook in one agreed location, such as a shared folder.

**Step 2: Clean with a script.** A Python (pandas) script that:
- trims extra spaces and fixes capital letters
- maps all region labels to one standard name (`Asaba`, `asaba `, `ASB` become `Asaba`)
- maps every warehouse's product codes to one master SKU list
- standardises product names
- removes duplicate rows
- checks data types (dates as dates, quantities and amounts as numbers)
- writes any rows it could not fix to an **error log** for a person to review

**Step 3: Store.** Load the clean data into one place, such as a SQL database or a set of clean tables.

**Step 4: Report.** Connect Power BI to the clean data and set up **scheduled refresh** to run each morning.

**Step 5: Check.** Compare the new report with one manually built week to confirm the numbers match.

```
Warehouse CSVs (x3)  ┐
                     ├─►  Cleaning script  ─►  Clean data  ─►  Power BI  ─►  Daily refreshed dashboard
Supplier workbook    ┘     (Python)            (SQL/tables)    (scheduled
                                                                refresh)
```

## Dashboard Plan (Planned)

| Page | What it should show |
|---|---|
| **Sales performance** | Total sales, sales trend over time, sales by warehouse, top and bottom products |
| **Stock levels** | Current stock by warehouse and product |
| **Stockout risk** | Products that are low on stock or likely to run out soon, ranked by risk |
| **Supplier performance** *(optional)* | Delivery records from the supplier workbook, such as late or short deliveries |

Filters (slicers) for **warehouse**, **product**, **region** and **date**.

## Tools

| Tool | Planned use |
|---|---|
| Python (pandas) | Clean and combine the files |
| SQL | Store and query the clean data |
| Microsoft Excel | Supplier workbook and spot checks |
| Power BI | Dashboard and scheduled refresh |

## Suggested Folder Structure

```
delta-harvest-reporting/
│
├── README.md
├── data/
│   ├── raw/          # original files (never edit these)
│   └── clean/        # cleaned output
├── scripts/
│   └── clean_data.py # the cleaning script
├── sql/              # database queries
├── dashboard/
│   └── delta_harvest.pbix
├── docs/
│   └── project_brief.docx
└── screenshots/      # dashboard images
```

## How to Run (To Complete)

1. Put the latest warehouse CSVs and the supplier workbook in `data/raw/`.
2. Run the cleaning script: `python scripts/clean_data.py`
3. Check the error log for any rows that need a person to fix.
4. Refresh the Power BI report (or wait for the morning refresh).

*(Update these steps to match what you actually build.)*

## How Success Will Be Measured

| Measure | Before | Target |
|---|---|---|
| Time to produce the report | 1 to 2 days | Minutes |
| Age of data when management sees it | 3 to 4 days | Updated every morning |
| Manual copy and paste steps | Many | None |
| Duplicates, mismatched SKUs and region typos | Happen regularly | Caught and fixed by the script |

## Results (To Complete)

*Add your findings here when the project is done, for example: how long the new process takes, how many errors the script found, and what the dashboard revealed about sales and stockout risk. Add dashboard screenshots too.*

## Author

**Ondopinamo Iyore James**
Data Analyst | SQL, Excel, Power BI, Python
