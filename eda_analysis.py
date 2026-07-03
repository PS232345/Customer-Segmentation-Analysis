import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# ============================================================
# CUSTOMER SEGMENTATION ANALYSIS
# PHASE 2 - EXPLORATORY DATA ANALYSIS
# ============================================================

print("=" * 70)
print("CUSTOMER SEGMENTATION ANALYSIS - EDA")
print("=" * 70)

# ------------------------------------------------------------
# Load Cleaned Dataset
# ------------------------------------------------------------

df = pd.read_csv("cleaned_customer_data.csv")

# Convert Date Column
df["InvoiceDate"] = pd.to_datetime(df["InvoiceDate"])

print("\nDataset Loaded Successfully!")
print(f"Rows: {df.shape[0]:,}")
print(f"Columns: {df.shape[1]}")

# ------------------------------------------------------------
# Professional Theme
# ------------------------------------------------------------

plt.style.use("dark_background")
sns.set_theme(style="darkgrid")

# ============================================================
# CHART 1 - REVENUE DISTRIBUTION
# ============================================================

print("\nGenerating Revenue Distribution Chart...")

plt.figure(figsize=(12, 6))

sns.histplot(
    df["Revenue"],
    bins=50,
    kde=True
)

plt.title(
    "Revenue Distribution",
    fontsize=16,
    fontweight="bold"
)

plt.xlabel("Revenue (£)")
plt.ylabel("Frequency")

plt.tight_layout()
plt.savefig("revenue_distribution.png", dpi=300)

plt.show()

# ============================================================
# CHART 2 - TOP 10 COUNTRIES
# ============================================================

print("Generating Top Countries Chart...")

top_countries = (
    df.groupby("Country")["Revenue"]
    .sum()
    .sort_values(ascending=False)
    .head(10)
)

plt.figure(figsize=(12, 6))

sns.barplot(
    x=top_countries.values,
    y=top_countries.index
)

plt.title(
    "Top 10 Countries by Revenue",
    fontsize=16,
    fontweight="bold"
)

plt.xlabel("Revenue (£)")
plt.ylabel("Country")

plt.tight_layout()
plt.savefig("top_countries.png", dpi=300)

plt.show()

# ============================================================
# CHART 3 - TOP 10 CUSTOMERS
# ============================================================

print("Generating Top Customers Chart...")

top_customers = (
    df.groupby("CustomerID")["Revenue"]
    .sum()
    .sort_values(ascending=False)
    .head(10)
)

plt.figure(figsize=(12, 6))

sns.barplot(
    x=top_customers.values,
    y=top_customers.index.astype(str)
)

plt.title(
    "Top 10 Customers by Revenue",
    fontsize=16,
    fontweight="bold"
)

plt.xlabel("Revenue (£)")
plt.ylabel("Customer ID")

plt.tight_layout()
plt.savefig("top_customers.png", dpi=300)

plt.show()

# ============================================================
# CHART 4 - MONTHLY SALES TREND
# ============================================================

print("Generating Monthly Sales Trend Chart...")

monthly_sales = (
    df.set_index("InvoiceDate")
    .resample("ME")["Revenue"]
    .sum()
)

plt.figure(figsize=(14, 6))

plt.plot(
    monthly_sales.index,
    monthly_sales.values,
    linewidth=3,
    marker="o"
)

plt.title(
    "Monthly Revenue Trend",
    fontsize=16,
    fontweight="bold"
)

plt.xlabel("Month")
plt.ylabel("Revenue (£)")

plt.grid(True)

plt.tight_layout()
plt.savefig("monthly_sales_trend.png", dpi=300)

plt.show()

# ============================================================
# CHART 5 - TOP PRODUCTS
# ============================================================

print("Generating Top Products Chart...")

top_products = (
    df.groupby("Description")["Revenue"]
    .sum()
    .sort_values(ascending=False)
    .head(10)
)

plt.figure(figsize=(12, 7))

sns.barplot(
    x=top_products.values,
    y=top_products.index
)

plt.title(
    "Top 10 Products by Revenue",
    fontsize=16,
    fontweight="bold"
)

plt.xlabel("Revenue (£)")
plt.ylabel("Product")

plt.tight_layout()
plt.savefig("top_products.png", dpi=300)

plt.show()

# ============================================================
# BUSINESS INSIGHTS
# ============================================================

print("\n" + "=" * 70)
print("BUSINESS INSIGHTS")
print("=" * 70)

print(f"\nTotal Revenue: £{df['Revenue'].sum():,.2f}")
print(f"Total Customers: {df['CustomerID'].nunique():,}")
print(f"Total Orders: {df['InvoiceNo'].nunique():,}")

print("\nEDA Completed Successfully!")

print("\nGenerated Files:")
print("✓ revenue_distribution.png")
print("✓ top_countries.png")
print("✓ top_customers.png")
print("✓ monthly_sales_trend.png")
print("✓ top_products.png")

