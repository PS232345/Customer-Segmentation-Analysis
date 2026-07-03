# Customer Segmentation Analysis

A data cleaning and exploratory analysis pipeline for the Online Retail dataset — uncovering revenue trends, top customers, top countries, and monthly sales patterns as a foundation for customer segmentation.

![Python](https://img.shields.io/badge/Python-3.11-blue)
![License](https://img.shields.io/badge/License-MIT-lightgrey)
<img width="1920" height="965" alt="Executive Sales Dashboard" src="https://github.com/user-attachments/assets/6f465e26-2d9f-4f84-9008-b096c32b590a" />
<img width="1920" height="974" alt="Customer Segmentation" src="https://github.com/user-attachments/assets/8ae490c6-d2b4-4302-83dd-d9a8a54dc58e" />
<img width="1920" height="976" alt="Customer Lifetime Value Analysis" src="https://github.com/user-attachments/assets/6ce6adc5-782a-4431-a625-9e25c279417b" />

---

## 📌 Overview

This project processes raw e-commerce transaction data from the UCI Online Retail dataset, cleans it, engineers key business features, and produces a business overview (revenue, orders, customers, top countries/customers, and monthly trends). The cleaned dataset serves as the foundation for downstream customer segmentation (e.g., RFM analysis, clustering).

> **Phase 1** of this project covers data cleaning and business overview. Segmentation modeling (RFM/K-Means) is planned as a follow-up phase.

---

## ✨ Features

- Robust data cleaning: removes missing Customer IDs, cancelled orders, and invalid (negative/zero) quantities and prices
- Feature engineering: Revenue, Month, and Year columns derived from raw transaction data
- Business KPI summary: total revenue, total orders, total customers, average order value
- Top 10 countries by revenue
- Top 10 customers by revenue
- Monthly sales trend summary
- Data quality report (missing value check)
- Exports a cleaned, analysis-ready CSV

---

## 🗂️ Dataset

- **Source:** [Online Retail Dataset](https://archive.ics.uci.edu/dataset/352/online+retail) (UCI Machine Learning Repository)
- **File:** `OnlineRetail.csv`
- Transactional data for a UK-based online retailer, covering invoices, products, quantities, prices, customers, and countries

---

## 🛠️ Tech Stack

| Category | Tools |
|---|---|
| Language | Python 3.11 |
| Data Handling | pandas, NumPy |

---

## 🔄 Workflow

1. **Load Data** — Read raw transactional CSV (`latin1` encoding)
2. **Clean Data** — Drop missing Customer IDs, cancelled invoices (`InvoiceNo` starting with "C"), and negative/zero quantities or prices
3. **Feature Engineering** — Create `Revenue` (Quantity × UnitPrice), extract `Month`/`Year` from `InvoiceDate`
4. **Business KPIs** — Calculate total revenue, total orders, total customers, average order value
5. **Aggregations** — Top 10 countries and top 10 customers by revenue, monthly sales trend
6. **Data Quality Check** — Report remaining missing values
7. **Export** — Save cleaned dataset as `cleaned_customer_data.csv`

---

## 📁 Project Structure

```
Customer Segmentation Analysis/
│
├── customer_segmentation.py     # main data cleaning & analysis script
├── OnlineRetail.csv             # raw dataset (not included)
├── cleaned_customer_data.csv    # cleaned output (generated)
├── requirements.txt
└── README.md
```

---

## ⚙️ Installation

```bash
# Clone the repository
git clone https://github.com/<your-username>/customer-segmentation-analysis.git
cd customer-segmentation-analysis

# Create a virtual environment
python -m venv .venv
.venv\Scripts\activate      # Windows
source .venv/bin/activate   # macOS/Linux

# Install dependencies
pip install -r requirements.txt
```

### requirements.txt
```
pandas
numpy
```

---

## ▶️ Usage

1. Download the [Online Retail dataset](https://archive.ics.uci.edu/dataset/352/online+retail) and place it in the project root as `OnlineRetail.csv`.
2. Run the script:
   ```bash
   python customer_segmentation.py
   ```
3. Review the printed business overview, top countries/customers, and monthly trends in the console.
4. Use the generated `cleaned_customer_data.csv` for further analysis or visualization.

---

## 🚀 Future Improvements

- **Phase 2:** RFM (Recency, Frequency, Monetary) analysis
- **Phase 3:** K-Means clustering to segment customers into actionable groups
- Visualize segments with Power BI or Matplotlib/Seaborn
- Add cohort analysis for customer retention over time
- Automate the pipeline with a config file for different datasets

---

## 👤 Author

**Prachi Sable**
B.E. Artificial Intelligence & Data Science, GSMCOE, Pune

---

## 📄 License

This project is licensed under the MIT License.
