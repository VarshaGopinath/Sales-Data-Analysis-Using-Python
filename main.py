"""
Sales Data Analysis Using Python
Reads one or more CSV files from the data/ folder, cleans the data,
analyzes sales trends, and saves reports and charts in outputs/.
"""

from pathlib import Path
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

BASE_DIR = Path(__file__).resolve().parent
DATA_DIR = BASE_DIR / "data"
OUTPUT_DIR = BASE_DIR / "outputs"

REQUIRED_COLUMNS = [
    "Order_ID", "Date", "City", "Product",
    "Quantity", "Unit_Price", "Sales"
]

def load_sales_data():
    """Load and combine every CSV file in the data folder."""
    csv_files = list(DATA_DIR.glob("*.csv"))
    if not csv_files:
        raise FileNotFoundError(
            "No CSV files found. Add sales CSV file(s) to the data folder."
        )

    frames = [pd.read_csv(file) for file in csv_files]
    sales = pd.concat(frames, ignore_index=True)

    missing_columns = [col for col in REQUIRED_COLUMNS if col not in sales.columns]
    if missing_columns:
        raise ValueError(f"CSV file(s) are missing columns: {missing_columns}")

    print(f"Loaded {len(sales)} rows from {len(csv_files)} CSV file(s).")
    return sales

def clean_sales_data(sales):
    """Clean missing values, data types, and invalid records."""
    sales = sales.copy()
    sales = sales.drop_duplicates()

    sales["Date"] = pd.to_datetime(sales["Date"], errors="coerce")
    for col in ["Quantity", "Unit_Price", "Sales"]:
        sales[col] = pd.to_numeric(sales[col], errors="coerce")

    # Fill missing text values with the most common value.
    for col in ["City", "Product"]:
        if sales[col].isna().any():
            sales[col] = sales[col].fillna(sales[col].mode().iloc[0])

    # Fill missing numeric values with the column median.
    for col in ["Quantity", "Unit_Price"]:
        sales[col] = sales[col].fillna(sales[col].median())

    # Recalculate sales so it is consistent with quantity and unit price.
    sales["Sales"] = sales["Quantity"] * sales["Unit_Price"]

    # Remove rows with unusable dates or invalid negative values.
    sales = sales.dropna(subset=["Date"])
    sales = sales[
        (sales["Quantity"] > 0) &
        (sales["Unit_Price"] >= 0) &
        (sales["Sales"] >= 0)
    ]

    sales["Month"] = sales["Date"].dt.to_period("M").astype(str)
    return sales

def analyze_sales(sales):
    """Create monthly, product, and city sales summaries."""
    monthly_sales = sales.groupby("Month", as_index=False)["Sales"].sum()
    product_sales = (
        sales.groupby("Product", as_index=False)
        .agg(Total_Sales=("Sales", "sum"), Units_Sold=("Quantity", "sum"))
        .sort_values("Total_Sales", ascending=False)
    )
    city_sales = (
        sales.groupby("City", as_index=False)["Sales"]
        .sum()
        .sort_values("Sales", ascending=False)
    )
    return monthly_sales, product_sales, city_sales

def create_charts(monthly_sales, product_sales, city_sales):
    """Save charts using Matplotlib."""
    OUTPUT_DIR.mkdir(exist_ok=True)

    plt.figure(figsize=(10, 5))
    plt.plot(monthly_sales["Month"], monthly_sales["Sales"], marker="o")
    plt.title("Monthly Sales Trend")
    plt.xlabel("Month")
    plt.ylabel("Sales")
    plt.xticks(rotation=45)
    plt.tight_layout()
    plt.savefig(OUTPUT_DIR / "monthly_sales_trend.png")
    plt.close()

    plt.figure(figsize=(8, 5))
    plt.bar(product_sales["Product"], product_sales["Total_Sales"])
    plt.title("Total Sales by Product")
    plt.xlabel("Product")
    plt.ylabel("Sales")
    plt.xticks(rotation=25)
    plt.tight_layout()
    plt.savefig(OUTPUT_DIR / "top_selling_products.png")
    plt.close()

    plt.figure(figsize=(8, 5))
    plt.bar(city_sales["City"], city_sales["Sales"])
    plt.title("Sales by City")
    plt.xlabel("City")
    plt.ylabel("Sales")
    plt.xticks(rotation=25)
    plt.tight_layout()
    plt.savefig(OUTPUT_DIR / "sales_by_city.png")
    plt.close()

def main():
    OUTPUT_DIR.mkdir(exist_ok=True)

    raw_sales = load_sales_data()
    sales = clean_sales_data(raw_sales)
    monthly_sales, product_sales, city_sales = analyze_sales(sales)

    sales.to_csv(OUTPUT_DIR / "cleaned_sales_data.csv", index=False)
    monthly_sales.to_csv(OUTPUT_DIR / "monthly_sales_summary.csv", index=False)
    product_sales.to_csv(OUTPUT_DIR / "product_sales_summary.csv", index=False)
    city_sales.to_csv(OUTPUT_DIR / "city_sales_summary.csv", index=False)

    create_charts(monthly_sales, product_sales, city_sales)

    total_revenue = sales["Sales"].sum()
    best_product = product_sales.iloc[0]
    best_city = city_sales.iloc[0]

    print("\n========== SALES ANALYSIS REPORT ==========")
    print(f"Total orders       : {len(sales)}")
    print(f"Total revenue      : Rs. {total_revenue:,.2f}")
    print(f"Top-selling product: {best_product['Product']}")
    print(f"Best sales city    : {best_city['City']}")
    print("\nMonthly sales:")
    print(monthly_sales.to_string(index=False))
    print("\nProduct performance:")
    print(product_sales.to_string(index=False))
    print("\nSales by city:")
    print(city_sales.to_string(index=False))
    print(f"\nReports and charts saved in: {OUTPUT_DIR}")
    print("Analysis completed successfully!")

if __name__ == "__main__":
    main()
