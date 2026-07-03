import pandas as pd
import matplotlib.pyplot as plt
from sklearn.preprocessing import StandardScaler
from sklearn.cluster import KMeans

# ============================================================
# CUSTOMER SEGMENTATION ANALYSIS
# PHASE 4 - K-MEANS CLUSTERING
# ============================================================

print("=" * 70)
print("K-MEANS CUSTOMER CLUSTERING")
print("=" * 70)

# ------------------------------------------------------------
# Load RFM Dataset
# ------------------------------------------------------------

rfm = pd.read_csv("customer_segments.csv")

# ------------------------------------------------------------
# Features
# ------------------------------------------------------------

features = rfm[
    ["Recency",
     "Frequency",
     "Monetary"]
]

# ------------------------------------------------------------
# Scaling
# ------------------------------------------------------------

scaler = StandardScaler()

scaled_features = scaler.fit_transform(features)

print("\nData Standardized Successfully")

# ------------------------------------------------------------
# K-Means
# ------------------------------------------------------------

kmeans = KMeans(
    n_clusters=4,
    random_state=42,
    n_init=10
)

rfm["Cluster"] = kmeans.fit_predict(
    scaled_features
)

print("\nClusters Created Successfully")

# ------------------------------------------------------------
# Cluster Summary
# ------------------------------------------------------------

cluster_summary = (
    rfm.groupby("Cluster")
    [["Recency",
      "Frequency",
      "Monetary"]]
    .mean()
)

print("\nCluster Summary:")
print(cluster_summary)

# ------------------------------------------------------------
# Cluster Names
# ------------------------------------------------------------

cluster_names = {
    0: "VIP Customers",
    1: "Regular Customers",
    2: "At Risk Customers",
    3: "New Customers"
}

rfm["Customer_Type"] = (
    rfm["Cluster"]
    .map(cluster_names)
)

print("\nCustomer Type Distribution:")

print(
    rfm["Customer_Type"]
    .value_counts()
)

# ------------------------------------------------------------
# Visualization
# ------------------------------------------------------------

plt.style.use("dark_background")

plt.figure(figsize=(12,8))

scatter = plt.scatter(
    rfm["Frequency"],
    rfm["Monetary"],
    c=rfm["Cluster"],
    s=80,
    alpha=0.8
)

plt.title(
    "Customer Segmentation using K-Means",
    fontsize=16,
    fontweight="bold"
)

plt.xlabel("Frequency")
plt.ylabel("Monetary Value (£)")

plt.tight_layout()

plt.savefig(
    "kmeans_clusters.png",
    dpi=300
)

plt.show()

# ------------------------------------------------------------
# Export
# ------------------------------------------------------------

rfm.to_csv(
    "customer_clusters.csv",
    index=False
)

print("\nFiles Generated:")
print("✓ customer_clusters.csv")
print("✓ kmeans_clusters.png")
