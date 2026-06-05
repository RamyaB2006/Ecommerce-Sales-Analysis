import pandas as pd
import matplotlib.pyplot as plt
import os

try:
    # Create visualization folder if it doesn't exist
    os.makedirs("visualizations", exist_ok=True)

    # LOAD DATASET
    df = pd.read_csv("data/sales_data.csv")

    print("Dataset Loaded Successfully!\n")

    # Display first 5 rows
    print(df.head())

    # DATA CLEANING
    df.drop_duplicates(inplace=True)
    df.dropna(inplace=True)

    print("\nDataset Info:")
    print(df.info())

    # BASIC ANALYSIS
    total_sales = df["Total_Sales"].sum()
    avg_sales = df["Total_Sales"].mean()
    max_sales = df["Total_Sales"].max()
    min_sales = df["Total_Sales"].min()

    print("\n SALES SUMMARY ")
    print(f"Total Sales: {total_sales}")
    print(f"Average Sales: {avg_sales:.2f}")
    print(f"Highest Sale: {max_sales}")
    print(f"Lowest Sale: {min_sales}")

    # BAR CHART
    product_sales = df.groupby("Product")["Total_Sales"].sum()

    plt.figure(figsize=(10, 5))
    product_sales.plot(kind="bar")
    plt.title("Sales by Product")
    plt.xlabel("Product")
    plt.ylabel("Total Sales")
    plt.xticks(rotation=45)
    plt.tight_layout()
    plt.savefig("visualizations/sales_by_product.png")
    plt.show()

    # LINE CHART
    df["Date"] = pd.to_datetime(df["Date"])

    monthly_sales = (
        df.groupby(df["Date"].dt.month)["Total_Sales"]
        .sum()
        .sort_index()
    )

    plt.figure(figsize=(8, 5))
    monthly_sales.plot(kind="line", marker="o")
    plt.title("Monthly Sales Trend")
    plt.xlabel("Month")
    plt.ylabel("Total Sales")
    plt.grid(True)
    plt.tight_layout()
    plt.savefig("visualizations/monthly_sales_trend.png")
    plt.show()

    # PIE CHART
    region_sales = df.groupby("Region")["Total_Sales"].sum()

    plt.figure(figsize=(7, 7))
    region_sales.plot(
        kind="pie",
        autopct="%1.1f%%"
    )
    plt.title("Sales Distribution by Region")
    plt.ylabel("")
    plt.tight_layout()
    plt.savefig("visualizations/region_sales_distribution.png")
    plt.show()

    # TOP SELLING PRODUCT
    top_product = product_sales.idxmax()
    top_product_sales = product_sales.max()

    print("\n----- INSIGHTS -----")
    print(f"Top Selling Product: {top_product}")
    print(f"Sales Generated: {top_product_sales}")
    print(f"Number of Products: {df['Product'].nunique()}")
    print(f"Number of Customers: {df['Customer_ID'].nunique()}")
    print(f"Regions Covered: {df['Region'].nunique()}")

    print("\nAnalysis Completed Successfully!")
    print("Charts saved in 'visualizations' folder.")

except FileNotFoundError:
    print("Error: sales_data.csv file not found!")

except KeyError as e:
    print(f"Error: Missing column {e}")

except Exception as e:
    print("Error:", e)