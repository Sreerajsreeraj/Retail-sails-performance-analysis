import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

# Set visual style for charts
sns.set_theme(style="whitegrid")
plt.rcParams["figure.figsize"] = (10, 5)

# ---------------------------------------------------------
# 1. LOAD RAW DATA & PREPROCESSING
# ---------------------------------------------------------
print("Loading raw data...")
df = pd.read_csv("data/retail_sales_raw.csv")

# Drop duplicate records based on order_id
df_clean = df.drop_duplicates(subset=["order_id"]).copy()

# Fix region casing (convert "EAST" -> "East")
df_clean["region"] = df_clean["region"].str.title()

# Fill missing discount percentages: (discount_amount / gross_amount) * 100
df_clean["discount_pct"] = df_clean["discount_pct"].fillna(
    (df_clean["discount_amount"] / df_clean["gross_amount"]) * 100
)

# Fill missing customer ratings with median (4.0)
df_clean["customer_rating"] = df_clean["customer_rating"].fillna(
    df_clean["customer_rating"].median()
)

# Convert order_date to datetime
df_clean["order_date"] = pd.to_datetime(df_clean["order_date"])

# Export clean dataset for Power BI
df_clean.to_csv("retail_sales_cleaned.csv", index=False)
print("✅ Clean dataset saved as 'retail_sales_cleaned.csv'")

# ---------------------------------------------------------
# 2. KEY PERFORMANCE INDICATORS (KPIs)
# ---------------------------------------------------------
# ---------------------------------------------------------
# 2. KEY PERFORMANCE INDICATORS (KPIs)
# ---------------------------------------------------------
total_sales = df_clean["net_amount"].sum()
total_orders = len(df_clean)
aov = df_clean["net_amount"].mean()
return_rate = df_clean["is_returned"].mean() * 100

# Top selling product by Quantity (Units Sold)
top_product_qty = df_clean.groupby("product_name")["quantity"].sum().idxmax()
top_product_qty_val = df_clean.groupby("product_name")["quantity"].sum().max()

# Top selling product by Revenue ($)
top_product_rev = df_clean.groupby("product_name")["net_amount"].sum().idxmax()
top_product_rev_val = df_clean.groupby("product_name")["net_amount"].sum().max()

print("\n" + "=" * 50)
print("             EXECUTIVE KPI SUMMARY             ")
print("=" * 50)
print(f"Total Net Sales:          ${total_sales:,.2f}")
print(f"Total Clean Orders:       {total_orders:,}")
print(f"Average Order Value:      ${aov:,.2f}")
print(f"Overall Return Rate:      {return_rate:.2f}%")
print("-" * 50)
print(f"Most Sold (by Units):     {top_product_qty} ({top_product_qty_val:,} units)")
print(f"Most Sold (by Revenue):   {top_product_rev} (${top_product_rev_val:,.2f})")
print("=" * 50 + "\n")
# ---------------------------------------------------------
# 3. EDA VISUALIZATIONS
# ---------------------------------------------------------

# Chart 1: Monthly Net Sales Trend
df_clean['year_month'] = df_clean['order_date'].dt.to_period('M')
monthly_sales = df_clean.groupby('year_month')['net_amount'].sum().reset_index()
monthly_sales['year_month'] = monthly_sales['year_month'].astype(str)

plt.figure(figsize=(12, 5))
plt.plot(monthly_sales['year_month'], monthly_sales['net_amount'], marker='o', color='#1f77b4', linewidth=2)
plt.title('Monthly Net Revenue Trend', fontsize=14, fontweight='bold')
plt.xlabel('Year-Month')
plt.ylabel('Net Sales ($)')
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig('chart1_monthly_sales_trend.png')
plt.show()

# Chart 2: Net Revenue by Category
cat_sales = df_clean.groupby('product_category')['net_amount'].sum().sort_values(ascending=False).reset_index()

plt.figure(figsize=(10, 5))
sns.barplot(data=cat_sales, x='net_amount', y='product_category', palette='Blues_r')
plt.title('Net Revenue by Product Category', fontsize=14, fontweight='bold')
plt.xlabel('Net Revenue ($)')
plt.ylabel('Product Category')
plt.tight_layout()
plt.savefig('chart2_revenue_by_category.png')
plt.show()

# Chart 3: Return Rate by Product Category
cat_returns = df_clean.groupby('product_category')['is_returned'].mean().sort_values(ascending=False).reset_index()
cat_returns['return_pct'] = cat_returns['is_returned'] * 100

plt.figure(figsize=(10, 5))
sns.barplot(data=cat_returns, x='return_pct', y='product_category', palette='Reds_r')
plt.title('Return Rate (%) by Product Category', fontsize=14, fontweight='bold')
plt.xlabel('Return Rate (%)')
plt.ylabel('Product Category')
plt.tight_layout()
plt.savefig('chart3_return_rate_by_category.png')
plt.show()

# Chart 4: revenue by Region
region_sales = df_clean.groupby('region')['net_amount'].sum().sort_values(ascending=False).reset_index()

plt.figure(figsize=(10, 5))
plt.pie(region_sales['net_amount'], labels=region_sales['region'], autopct='%1.1f%%', startangle=90, colors=sns.color_palette('pastel'))
plt.title('Revenue Distribution by Region', fontsize=14, fontweight='bold')
plt.tight_layout()
plt.savefig('chart4_revenue_by_region.png')
plt.show()