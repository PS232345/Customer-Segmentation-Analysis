import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# ============================================================
# CUSTOMER LIFETIME VALUE ANALYSIS
# ============================================================

print("=" * 70)
print("CUSTOMER LIFETIME VALUE ANALYSIS")
print("=" * 70)

# Load Data
df = pd.read_csv("cleaned_customer_data.csv")

# ------------------------------------------------------------
# CLV Calculation
# ------------------------------------------------------------

clv = df.groupby("CustomerID").agg({
    "Revenue": ["sum", "mean"],
    "InvoiceNo": "nunique"
})

clv.columns = [
    "Total_Revenue",
    "Average_Order_Value",
    "Purchase_Frequency"
]

# Simple CLV Formula
clv["CLV"] = (
    clv["Average_Order_Value"]
    * clv["Purchase_Frequency"]
)

# ------------------------------------------------------------
# Top Customers
# ------------------------------------------------------------

top_clv = (
    clv.sort_values(
        "CLV",
        ascending=False
    )
)

print("\nTop 10 Customers by CLV\n")
print(
    top_clv[
        ["CLV",
         "Total_Revenue",
         "Purchase_Frequency"]
    ].head(10)
)

# ------------------------------------------------------------
# Visualization
# ------------------------------------------------------------

plt.style.use("dark_background")

plt.figure(figsize=(12,6))

sns.histplot(
    clv["CLV"],
    bins=40,
    kde=True
)

plt.title(
    "Customer Lifetime Value Distribution",
    fontsize=16,
    fontweight="bold"
)

plt.xlabel("CLV")
plt.ylabel("Customers")

plt.tight_layout()

plt.savefig(
    "customer_clv_distribution.png",
    dpi=300
)

plt.show()

# ------------------------------------------------------------
# CLV Categories
# ------------------------------------------------------------

clv["CLV_Category"] = pd.qcut(
    clv["CLV"],
    3,
    labels=[
        "Low Value",
        "Medium Value",
        "High Value"
    ]
)

print("\nCLV Categories\n")
print(
    clv["CLV_Category"]
    .value_counts()
)

# ------------------------------------------------------------
# Export
# ------------------------------------------------------------

clv.to_csv(
    "customer_clv.csv"
)

print("\nFiles Generated:")
print("✓ customer_clv.csv")
print("✓ customer_clv_distribution.png")
