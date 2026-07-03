import pandas as pd
import numpy as np

# ============================================================
# CUSTOMER SEGMENTATION ANALYSIS
# Phase 1: Data Cleaning + Business Overview
# ============================================================

print("\n" + "="*70)
print("        CUSTOMER SEGMENTATION ANALYSIS")
print("="*70)

# ============================================================
# LOAD DATASET
# ============================================================

try:
    df = pd.read_csv("OnlineRetail.csv", encoding="latin1")
    print("\nDataset Loaded Successfully!")
except Exception as e:
    print(f"\nError Loading Dataset: {e}")
    exit()

# ============================================================
# DATASET OVERVIEW
# ============================================================

print("\n" + "="*70)
print("DATASET OVERVIEW")
print("="*70)

print(f"\nRows    : {df.shape[0]:,}")
print(f"Columns : {df.shape[1]}")

print("\nColumn Names:")
for col in df.columns:
    print(f"• {col}")

# ============================================================
# DATA CLEANING
# ============================================================

print("\n" + "="*70)
print("DATA CLEANING")
print("="*70)

original_rows = len(df)

# Remove missing Customer IDs
df = df.dropna(subset=["CustomerID"])

# Remove cancelled invoices
df = df[~df["InvoiceNo"].astype(str).str.startswith("C")]

# Remove negative quantities
df = df[df["Quantity"] > 0]

# Remove negative prices
df = df[df["UnitPrice"] > 0]

cleaned_rows = len(df)

print(f"\nOriginal Records : {original_rows:,}")
print(f"Clean Records    : {cleaned_rows:,}")
print(f"Removed Records  : {original_rows-cleaned_rows:,}")

# ============================================================
# FEATURE ENGINEERING
# ============================================================

print("\n" + "="*70)
print("FEATURE ENGINEERING")
print("="*70)

# Revenue Column
df["Revenue"] = df["Quantity"] * df["UnitPrice"]

print("\nRevenue column created successfully.")

# Convert InvoiceDate
df["InvoiceDate"] = pd.to_datetime(df["InvoiceDate"])

# Extract Month and Year
df["Month"] = df["InvoiceDate"].dt.month
df["Year"] = df["InvoiceDate"].dt.year

# ============================================================
# BUSINESS KPIs
# ============================================================

print("\n" + "="*70)
print("BUSINESS OVERVIEW")
print("="*70)

total_revenue = df["Revenue"].sum()
total_orders = df["InvoiceNo"].nunique()
total_customers = df["CustomerID"].nunique()
avg_order_value = total_revenue / total_orders

print(f"\nTotal Revenue       : £{total_revenue:,.2f}")
print(f"Total Orders        : {total_orders:,}")
print(f"Total Customers     : {total_customers:,}")
print(f"Average Order Value : £{avg_order_value:,.2f}")

# ============================================================
# TOP 10 COUNTRIES
# ============================================================

print("\n" + "="*70)
print("TOP 10 COUNTRIES BY REVENUE")
print("="*70)

country_revenue = (
    df.groupby("Country")["Revenue"]
    .sum()
    .sort_values(ascending=False)
    .head(10)
)

print(country_revenue)

# ============================================================
# TOP 10 CUSTOMERS
# ============================================================

print("\n" + "="*70)
print("TOP 10 CUSTOMERS BY REVENUE")
print("="*70)

top_customers = (
    df.groupby("CustomerID")["Revenue"]
    .sum()
    .sort_values(ascending=False)
    .head(10)
)

print(top_customers)

# ============================================================
# MONTHLY SALES TREND
# ============================================================

print("\n" + "="*70)
print("MONTHLY SALES SUMMARY")
print("="*70)

monthly_sales = (
    df.groupby(["Year", "Month"])["Revenue"]
    .sum()
    .reset_index()
)

print(monthly_sales.head())

# ============================================================
# DATA QUALITY REPORT
# ============================================================

print("\n" + "="*70)
print("DATA QUALITY REPORT")
print("="*70)

print("\nMissing Values:")
print(df.isnull().sum())

# ============================================================
# SAVE CLEANED DATA
# ============================================================

df.to_csv("cleaned_customer_data.csv", index=False)

print("\nCleaned dataset exported successfully!")
print("File: cleaned_customer_data.csv")
