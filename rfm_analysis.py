import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

# ============================================================
# CUSTOMER SEGMENTATION ANALYSIS
# PHASE 3 - RFM ANALYSIS
# ============================================================

print("=" * 70)
print("RFM CUSTOMER SEGMENTATION")
print("=" * 70)

# ------------------------------------------------------------
# Load Data
# ------------------------------------------------------------

df = pd.read_csv("cleaned_customer_data.csv")

df["InvoiceDate"] = pd.to_datetime(df["InvoiceDate"])

# ------------------------------------------------------------
# Create Snapshot Date
# ------------------------------------------------------------

snapshot_date = df["InvoiceDate"].max() + pd.Timedelta(days=1)

# ------------------------------------------------------------
# Calculate RFM
# ------------------------------------------------------------

rfm = df.groupby("CustomerID").agg({
    "InvoiceDate": lambda x: (snapshot_date - x.max()).days,
    "InvoiceNo": "nunique",
    "Revenue": "sum"
})

rfm.columns = ["Recency", "Frequency", "Monetary"]

print("\nRFM Table Created Successfully")
print(rfm.head())

# ------------------------------------------------------------
# RFM Scores
# ------------------------------------------------------------

rfm["R_Score"] = pd.qcut(
    rfm["Recency"],
    5,
    labels=[5,4,3,2,1]
)

rfm["F_Score"] = pd.qcut(
    rfm["Frequency"].rank(method="first"),
    5,
    labels=[1,2,3,4,5]
)

rfm["M_Score"] = pd.qcut(
    rfm["Monetary"],
    5,
    labels=[1,2,3,4,5]
)

rfm["RFM_Score"] = (
    rfm["R_Score"].astype(str)
    + rfm["F_Score"].astype(str)
    + rfm["M_Score"].astype(str)
)

# ------------------------------------------------------------
# Customer Segmentation
# ------------------------------------------------------------

def customer_segment(row):

    r = int(row["R_Score"])
    f = int(row["F_Score"])

    if r >= 4 and f >= 4:
        return "Champions"

    elif r >= 3 and f >= 4:
        return "Loyal Customers"

    elif r >= 4 and f >= 2:
        return "Potential Loyalists"

    elif r <= 2 and f >= 3:
        return "At Risk"

    else:
        return "Lost Customers"

rfm["Segment"] = rfm.apply(customer_segment, axis=1)

# ------------------------------------------------------------
# Segment Summary
# ------------------------------------------------------------

print("\nCustomer Segments:")

segment_summary = (
    rfm["Segment"]
    .value_counts()
)

print(segment_summary)

# ------------------------------------------------------------
# Visualization
# ------------------------------------------------------------

plt.style.use("dark_background")

plt.figure(figsize=(10,6))

segment_summary.plot(
    kind="bar"
)

plt.title(
    "Customer Segmentation Distribution",
    fontsize=16,
    fontweight="bold"
)

plt.xlabel("Segment")
plt.ylabel("Number of Customers")

plt.tight_layout()

plt.savefig(
    "customer_segments.png",
    dpi=300
)

plt.show()

# ------------------------------------------------------------
# VIP Customers
# ------------------------------------------------------------

vip_customers = (
    rfm[rfm["Segment"]=="Champions"]
    .sort_values(
        "Monetary",
        ascending=False
    )
)

print("\nTop VIP Customers")

print(
    vip_customers[
        ["Recency",
         "Frequency",
         "Monetary"]
    ].head(10)
)

# ------------------------------------------------------------
# Export
# ------------------------------------------------------------

rfm.to_csv(
    "customer_segments.csv"
)

print("\nFiles Generated:")
print("✓ customer_segments.csv")
print("✓ customer_segments.png")
