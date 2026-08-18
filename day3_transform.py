import os
import pandas as pd

# 1. Input Path
input_path = r"F:\Data Analytices\Project_2_Sales_ETL_Pipeline\Data\cleaned\superstore_cleaned.csv"

# 2. Read Dataset
df = pd.read_csv(input_path)

print("=" * 60)
print("DAY 3 - DATA TRANSFORMATION & FEATURE ENGINEERING")
print("=" * 60)

print("Dataset Shape:", df.shape)
print("\nFirst 5 Rows:")
print(df.head())

# 3. Convert Dates to Datetime
df["order_date"] = pd.to_datetime(df["order_date"])
df["ship_date"] = pd.to_datetime(df["ship_date"])

# 4. Create Date Features
df["order_year"] = df["order_date"].dt.year
df["order_month"] = df["order_date"].dt.month
df["order_month_name"] = df["order_date"].dt.month_name()
df["order_quarter"] = df["order_date"].dt.quarter

# 5. Create Shipping Duration in Days (.dt.days जोडले आहे)
df["shipping_duration_days"] = (df["ship_date"] - df["order_date"]).dt.days

# 6. Create Profit Margin
zero_sales_count = (df["sales"] == 0).sum()
print(f"\nZero Sales Rows Check: {zero_sales_count}")

if zero_sales_count == 0:
    df["profit_margin"] = (df["profit"] / df["sales"]) * 100
else:
    df["profit_margin"] = df.apply(
        lambda x: (x["profit"] / x["sales"] * 100) if x["sales"] != 0 else 0,
        axis=1,
    )

# 7. Create Sales Category
df["sales_category"] = pd.cut(
    df["sales"],
    bins=[0, 100, 500, 1000, float("inf")],
    labels=["Low", "Medium", "High", "Very High"],
)

print("\nSales Category Value Counts:")
print(df["sales_category"].value_counts())

# 8. Create Profit Status
df["profit_status"] = df["profit"].apply(
    lambda x: "Profit" if x > 0 else "Loss" if x < 0 else "Break-even"
)

print("\nProfit Status Value Counts:")
print(df["profit_status"].value_counts())

# 9. Validation Preview (नाव दुरुस्त केले: shipping_duration_days)
new_columns = [
    "order_year",
    "order_month",
    "order_month_name",
    "order_quarter",
    "shipping_duration_days",
    "profit_margin",
    "sales_category",
    "profit_status",
]

print("\n" + "=" * 60)
print("NEW DERIVED COLUMNS PREVIEW")
print("=" * 60)
print(df[new_columns].head(10))

# 10. Processed Data Export
output_dir = r"F:\Data Analytices\Project_2_Sales_ETL_Pipeline\Data\processed"
os.makedirs(output_dir, exist_ok=True)
output_path = os.path.join(output_dir, "superstore_processed.csv")

df.to_csv(output_path, index=False)
print("\n" + "=" * 60)
print(f"✅ Processed dataset saved successfully at:\n'{output_path}'")
print("=" * 60)