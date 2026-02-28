"""
Sales Performance Analysis — Superstore Dataset
Author: Guilherme Dionysio
Stack: Python 3.12 | Pandas 3.x | Matplotlib | Seaborn | Openpyxl
"""

import pandas as pd
import matplotlib.pyplot as plt
import matplotlib.ticker as mticker
import seaborn as sns
import openpyxl
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.utils import get_column_letter
from pathlib import Path

# ─── Configuration ────────────────────────────────────────────────────────────

DATA_PATH  = Path("data/superstore.csv")
OUTPUT_DIR = Path("output")
OUTPUT_DIR.mkdir(exist_ok=True)

sns.set_theme(style="whitegrid", palette="Blues_d")
plt.rcParams["figure.dpi"]    = 150
plt.rcParams["font.family"]   = "DejaVu Sans"


# ─── 1. Load and clean data ───────────────────────────────────────────────────

def load_data(path: Path) -> pd.DataFrame:
    """Read CSV and apply basic cleaning."""
    df = pd.read_csv(path, encoding="latin-1")

    # Standardize column names
    df.columns = (
        df.columns
        .str.strip()
        .str.lower()
        .str.replace(" ", "_")
        .str.replace("-", "_")
    )

    # Parse dates
    df["order_date"] = pd.to_datetime(df["order_date"], dayfirst=False)
    df["ship_date"]  = pd.to_datetime(df["ship_date"],  dayfirst=False)

    # Drop duplicates and rows missing critical fields
    df = df.drop_duplicates()
    df = df.dropna(subset=["order_date", "sales", "product_name", "region"])

    # Helper columns
    df["year"]       = df["order_date"].dt.year
    df["month"]      = df["order_date"].dt.month
    df["year_month"] = df["order_date"].dt.to_period("M")

    print(f"[OK] Data loaded: {len(df):,} records | {df['year'].min()}–{df['year'].max()}")
    return df


# ─── 2. Analysis functions ────────────────────────────────────────────────────

def sales_by_month(df: pd.DataFrame) -> pd.DataFrame:
    return (
        df.groupby("year_month")["sales"]
        .sum()
        .reset_index()
        .rename(columns={"sales": "total_sales"})
    )


def top_products(df: pd.DataFrame, n: int = 5) -> pd.DataFrame:
    return (
        df.groupby("product_name")["sales"]
        .sum()
        .nlargest(n)
        .reset_index()
        .rename(columns={"sales": "total_sales"})
    )


def sales_by_region(df: pd.DataFrame) -> pd.DataFrame:
    return (
        df.groupby("region")["sales"]
        .sum()
        .reset_index()
        .rename(columns={"sales": "total_sales"})
        .sort_values("total_sales", ascending=True)
    )


def avg_ticket_by_category(df: pd.DataFrame) -> pd.DataFrame:
    return (
        df.groupby("category")["sales"]
        .mean()
        .reset_index()
        .rename(columns={"sales": "avg_ticket"})
        .sort_values("avg_ticket", ascending=False)
    )


# ─── 3. Charts ────────────────────────────────────────────────────────────────

def chart_sales_by_month(df_month: pd.DataFrame):
    fig, ax = plt.subplots(figsize=(14, 5))
    x = [str(p) for p in df_month["year_month"]]
    ax.plot(x, df_month["total_sales"], marker="o", linewidth=2, color="#0070C0")
    ax.fill_between(x, df_month["total_sales"], alpha=0.15, color="#0070C0")
    ax.set_title("Monthly Sales Evolution", fontsize=14, fontweight="bold", pad=15)
    ax.set_xlabel("Month")
    ax.set_ylabel("Total Sales (USD)")
    ax.yaxis.set_major_formatter(mticker.FuncFormatter(lambda v, _: f"${v:,.0f}"))
    plt.xticks(rotation=45, ha="right", fontsize=7)
    plt.tight_layout()
    fig.savefig(OUTPUT_DIR / "01_sales_by_month.png")
    plt.close()
    print("[OK] Chart saved: sales by month")


def chart_top_products(df_top: pd.DataFrame):
    fig, ax = plt.subplots(figsize=(10, 5))
    bars = ax.barh(df_top["product_name"], df_top["total_sales"], color="#0070C0")
    ax.bar_label(bars, fmt="$%.0f", padding=5, fontsize=9)
    ax.set_title("Top 5 Best-Selling Products", fontsize=14, fontweight="bold", pad=15)
    ax.set_xlabel("Total Sales (USD)")
    ax.xaxis.set_major_formatter(mticker.FuncFormatter(lambda v, _: f"${v:,.0f}"))
    labels = [n if len(n) <= 40 else n[:37] + "..." for n in df_top["product_name"]]
    ax.yaxis.set_major_locator(mticker.FixedLocator(range(len(labels))))
    ax.set_yticklabels(labels, fontsize=9)
    plt.tight_layout()
    fig.savefig(OUTPUT_DIR / "02_top_products.png")
    plt.close()
    print("[OK] Chart saved: top products")


def chart_sales_by_region(df_region: pd.DataFrame):
    fig, ax = plt.subplots(figsize=(8, 5))
    colors = ["#0070C0" if i == len(df_region) - 1 else "#90BFE0"
              for i in range(len(df_region))]
    bars = ax.barh(df_region["region"], df_region["total_sales"], color=colors)
    ax.bar_label(bars, fmt="$%.0f", padding=5, fontsize=10)
    ax.set_title("Sales by Region", fontsize=14, fontweight="bold", pad=15)
    ax.set_xlabel("Total Sales (USD)")
    ax.xaxis.set_major_formatter(mticker.FuncFormatter(lambda v, _: f"${v:,.0f}"))
    plt.tight_layout()
    fig.savefig(OUTPUT_DIR / "03_sales_by_region.png")
    plt.close()
    print("[OK] Chart saved: sales by region")


def chart_avg_ticket(df_ticket: pd.DataFrame):
    fig, ax = plt.subplots(figsize=(7, 4))
    bars = ax.bar(df_ticket["category"], df_ticket["avg_ticket"], color="#0070C0")
    ax.bar_label(bars, fmt="$%.2f", padding=5, fontsize=10)
    ax.set_title("Average Ticket by Category", fontsize=14, fontweight="bold", pad=15)
    ax.set_ylabel("Average Ticket (USD)")
    ax.yaxis.set_major_formatter(mticker.FuncFormatter(lambda v, _: f"${v:,.0f}"))
    plt.tight_layout()
    fig.savefig(OUTPUT_DIR / "04_avg_ticket_by_category.png")
    plt.close()
    print("[OK] Chart saved: average ticket by category")


# ─── 4. Export to Excel ───────────────────────────────────────────────────────

def export_excel(df: pd.DataFrame, df_month: pd.DataFrame,
                 df_top: pd.DataFrame, df_region: pd.DataFrame,
                 df_ticket: pd.DataFrame):

    path = OUTPUT_DIR / "sales_report.xlsx"
    wb   = openpyxl.Workbook()

    # Styles
    header_font = Font(name="Arial", bold=True, color="FFFFFF", size=11)
    header_fill = PatternFill("solid", fgColor="0070C0")
    center      = Alignment(horizontal="center", vertical="center")
    border_side = Side(style="thin", color="CCCCCC")
    thin_border = Border(left=border_side, right=border_side,
                         top=border_side, bottom=border_side)

    def style_sheet(ws, df_sheet, title):
        ws.title = title
        for col_idx, col_name in enumerate(df_sheet.columns, start=1):
            cell           = ws.cell(row=1, column=col_idx,
                                     value=col_name.replace("_", " ").title())
            cell.font      = header_font
            cell.fill      = header_fill
            cell.alignment = center
            cell.border    = thin_border
        for row_idx, row in enumerate(df_sheet.itertuples(index=False), start=2):
            for col_idx, value in enumerate(row, start=1):
                cell           = ws.cell(row=row_idx, column=col_idx, value=value)
                cell.border    = thin_border
                cell.alignment = Alignment(horizontal="center")
        for col_idx in range(1, len(df_sheet.columns) + 1):
            col_letter = get_column_letter(col_idx)
            max_len    = max(
                len(str(ws.cell(row=r, column=col_idx).value or ""))
                for r in range(1, ws.max_row + 1)
            )
            ws.column_dimensions[col_letter].width = min(max_len + 4, 50)

    # Summary sheet
    ws_summary       = wb.active
    ws_summary.title = "Summary"

    total_sales     = df["sales"].sum()
    avg_ticket      = df["sales"].mean()
    total_customers = df["customer_id"].nunique() if "customer_id" in df.columns else "N/A"
    total_orders    = df["order_id"].nunique()     if "order_id"   in df.columns else len(df)

    kpis = [
        ("Total Sales",     f"${total_sales:,.2f}"),
        ("Average Ticket",  f"${avg_ticket:,.2f}"),
        ("Total Customers", total_customers),
        ("Total Orders",    total_orders),
    ]
    for label, col in [("KPI", 1), ("Value", 2)]:
        cell           = ws_summary.cell(1, col, label)
        cell.font      = header_font
        cell.fill      = header_fill
        cell.alignment = center
    for i, (kpi, val) in enumerate(kpis, start=2):
        ws_summary.cell(i, 1, kpi).alignment = Alignment(horizontal="center")
        ws_summary.cell(i, 2, val).alignment = Alignment(horizontal="center")
    ws_summary.column_dimensions["A"].width = 22
    ws_summary.column_dimensions["B"].width = 20

    # Data sheets
    df_month_export               = df_month.copy()
    df_month_export["year_month"] = df_month_export["year_month"].astype(str)

    style_sheet(wb.create_sheet(), df_month_export, "Sales by Month")
    style_sheet(wb.create_sheet(), df_top,          "Top Products")
    style_sheet(wb.create_sheet(), df_region,       "Sales by Region")
    style_sheet(wb.create_sheet(), df_ticket,       "Avg Ticket by Category")

    wb.save(path)
    print(f"[OK] Excel report saved: {path}")


# ─── 5. Print insights ────────────────────────────────────────────────────────

def print_insights(df: pd.DataFrame, df_month: pd.DataFrame,
                   df_top: pd.DataFrame, df_region: pd.DataFrame,
                   df_ticket: pd.DataFrame):

    total = df["sales"].sum()
    top1  = df_top.iloc[0]
    reg1  = df_region.iloc[-1]
    cat1  = df_ticket.iloc[0]

    print("\n" + "=" * 52)
    print("  KEY INSIGHTS")
    print("=" * 52)
    print(f"  Total Sales:          ${total:>14,.2f}")
    print(f"  Top Product:          {top1['product_name'][:33]}")
    print(f"  └─ Revenue:           ${top1['total_sales']:>14,.2f}")
    print(f"  Top Region:           {reg1['region']}")
    print(f"  └─ Revenue:           ${reg1['total_sales']:>14,.2f}")
    print(f"  Highest Avg Ticket:   {cat1['category']}")
    print(f"  └─ Avg Ticket:        ${cat1['avg_ticket']:>14,.2f}")
    print("=" * 52 + "\n")


# ─── Main ─────────────────────────────────────────────────────────────────────

def main():
    print("\n[START] Sales performance analysis...\n")

    df        = load_data(DATA_PATH)
    df_month  = sales_by_month(df)
    df_top    = top_products(df)
    df_region = sales_by_region(df)
    df_ticket = avg_ticket_by_category(df)

    chart_sales_by_month(df_month)
    chart_top_products(df_top)
    chart_sales_by_region(df_region)
    chart_avg_ticket(df_ticket)

    export_excel(df, df_month, df_top, df_region, df_ticket)
    print_insights(df, df_month, df_top, df_region, df_ticket)

    print("[DONE] Analysis complete. Results saved in: output/\n")


if __name__ == "__main__":
    main()