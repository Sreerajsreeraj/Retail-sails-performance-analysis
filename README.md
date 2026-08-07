# Retail Sales Performance Analysis

An end-to-end analysis of retail sales data — cleaning raw data in Python, digging into it with SQL, and building an interactive dashboard to explore the results.

## What's in here

- **Raw and cleaned data** — a synthetic retail sales dataset (~15,000 orders) with details like order date, region, product category, discounts, returns, and customer ratings.
- **Python EDA script** (`eda_script.py/Analysis.py`) — loads the raw data, cleans it up (removes duplicates, fixes inconsistent region names, fills in missing values), and calculates key metrics like total sales, average order value, and return rate.
- **Charts** — four PNG charts covering monthly sales trends, revenue by category, return rate by category, and revenue by region.
- **Power BI dashboard** (`retail_sales_dashboard.pbix`) — an interactive dashboard built on the cleaned data, with cross-filtering between visuals.
- **Excel workbook** (`retail_sales_data.xlsx`) — the data in spreadsheet form.

## The data

Each order record includes: order ID, date, customer ID and segment, region, sales channel, product category and name, pricing, discounts, net amount, payment method, return status, and customer rating.

## How the cleaning works

The raw data had a few issues, which the Python script handles:
- Duplicate orders (same order ID) get dropped.
- Region names were inconsistently cased (e.g. "EAST" vs "East") — standardized to title case.
- Missing discount percentages get calculated from the discount amount and gross amount.
- Missing customer ratings get filled with the median rating.

The cleaned output feeds both the SQL queries and the Power BI dashboard.

## Key metrics calculated

- Total sales and total orders
- Average order value (AOV)
- Return rate
- Top-selling product by units sold and by revenue

## Tools used

Python (Pandas, NumPy, Matplotlib, Seaborn), SQL, Microsoft Excel, Power BI (including DAX measures).

## Why I built this

This was a portfolio project to practice the full analytics workflow — from messy raw data to a polished, interactive dashboard — the kind of work I'd expect to do as a Data Analyst.
