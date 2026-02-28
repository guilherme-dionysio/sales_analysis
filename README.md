# 📊 Sales Performance Analysis — Superstore Dataset

Exploratory data analysis on a retail dataset with 9,000+ records, identifying monthly trends, top products, regional performance, and average ticket by category.

---

## 🎯 Objective

Extract actionable insights from sales data to support business decisions around products, regions, and seasonality.

---

## 🛠️ Stack

| Tool | Purpose |
|------|---------|
| Python 3.12 | Core language |
| Pandas 3.x | Data manipulation and analysis |
| Matplotlib / Seaborn | Data visualization |
| Openpyxl | Formatted Excel export |

---

## 📁 Project Structure

```
sales_analysis/
├── data/
│   └── superstore.csv          # Raw dataset
├── output/
│   ├── 01_sales_by_month.png
│   ├── 02_top_products.png
│   ├── 03_sales_by_region.png
│   ├── 04_avg_ticket_by_category.png
│   └── sales_report.xlsx
├── sales_analysis.py           # Main script
├── requirements.txt
└── README.md
```

---

## 📈 Analyses

- **Monthly sales evolution** — trend over time with area chart
- **Top 5 products** — highest revenue products
- **Sales by region** — geographic performance comparison
- **Average ticket by category** — mean sale value per segment
- **KPI summary** — total sales, avg ticket, customers, orders exported to Excel

---

## 💡 Key Insights

- **Technology** accounts for **36.4%** of total revenue, leading all categories
- **West** region leads in sales volume with **$725,457**
- Top 5 products concentrate **6.7%** of total revenue across 9,994 orders
- Highest average ticket: **Technology** at **$452.71** per sale

## 📊 Output

![Sales by Month](screenshots/01_sales_by_month.png)
![Top Products](screenshots/02_top_products.png)
![Sales by Region](screenshots/03_sales_by_region.png)
![Avg Ticket](screenshots/04_avg_ticket_by_category.png)

---

## 🚀 How to Run

```bash
# Clone the repository
git clone https://github.com/guilherme-dionysio/sales_analysis
cd sales_analysis

# Create and activate virtual environment
python3 -m venv venv
source venv/bin/activate  # Linux/Mac
# venv\Scripts\activate   # Windows

# Install dependencies
pip install -r requirements.txt

# Run the analysis
python3 sales_analysis.py
```

Results will be generated in the `output/` folder.

---

## 📊 Sample Output

*(Add chart screenshots here after running)*

---

## 📦 Dataset

**Superstore Sales Dataset** — available on [Kaggle](https://www.kaggle.com/datasets/vivek468/superstore-dataset-final)

9,000+ sales records from a US retail chain including product, category, region, customer, and date information.

---

*Part of a data portfolio. See also: [Sales Pipeline End-to-End](https://github.com/guilherme-dionysio/sales-pipeline-end-to-end)*