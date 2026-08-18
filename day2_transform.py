import pandas as pd
import os

# 1. Load Raw Dataset
file_path = r"F:\Data Analytices\Project_2_Sales_ETL_Pipeline\Data\raw\Superstore.csv"

try:
    df = pd.read_csv(file_path, encoding="latin1")
    print("=" * 60)
    print("      SALES ETL PIPELINE - DAY 2 (TRANSFORMATION)")
    print("=" * 60)
    print("\n✅ Raw Dataset Loaded Successfully!")

    # -------------------------------------------------------------
    # 🔄 TRANSFORMATION 1: Clean Column Names to snake_case
    # -------------------------------------------------------------
    df.columns = (
        df.columns.str.strip()
        .str.lower()
        .str.replace(' ', '_')
        .str.replace('/', '_')
        .str.replace('-', '_')
    )
    print("\n1️⃣ Column Names Converted to snake_case:")
    print(df.columns.tolist())

    # -------------------------------------------------------------
    # 🔄 TRANSFORMATION 2: Convert Date Columns to datetime
    # -------------------------------------------------------------
    df['order_date'] = pd.to_datetime(df['order_date'], dayfirst=True)
    df['ship_date'] = pd.to_datetime(df['ship_date'], dayfirst=True)
    
    print("\n2️⃣ Date Data Types After Conversion:")
    print(df[['order_date', 'ship_date']].dtypes)

    # -------------------------------------------------------------
    # 🔄 TRANSFORMATION 3: Handle Postal Code Data Type
    # -------------------------------------------------------------
    df['postal_code'] = df['postal_code'].astype('Int64').astype('string')
    
    print("\n3️⃣ Postal Code Data Type & Null Check:")
    print(f"Data Type     : {df['postal_code'].dtype}")
    print(f"Missing Values: {df['postal_code'].isnull().sum()}")

    # -------------------------------------------------------------
    # 📊 SUMMARY OF DATA TYPES
    # -------------------------------------------------------------
    print("\n" + "=" * 60)
    print("         TRANSFORMED DATASET SUMMARY & INFO")
    print("=" * 60)
    print(df.info())

except FileNotFoundError:
    print(f"\n❌ Error: File not found at '{file_path}'. Check path!")
except Exception as e:
    print(f"\n❌ An error occurred: {e}")



print(df.isnull().sum()[df.isnull().sum() > 0])

df['postal_code'] = df['postal_code'].fillna('Unkonwn')
print("\n2️⃣ Missing Values After Handling Postal Code:")
print(f"Postal Code Null Count: {df['postal_code'].isnull().sum()}")

# 3️⃣ Duplicate Check

print("\n3️⃣ Duplicate Rows Check:")
print(f"Duplicate Rows Count: {df.duplicated().sum()}")

print("\n4️⃣ Date Columns Validation:")
print("Null Order Dates :", df['order_date'].isnull().sum())
print("Null Ship Dates  :", df['ship_date'].isnull().sum())
print("Order Date Range :", df['order_date'].min(), "to", df['order_date'].max())
print("Ship Date Range  :", df['ship_date'].min(), "to", df['ship_date'].max())

print("\n5️⃣ Numeric Columns Summary Statistics:")
numeric_columns = ['sales', 'quantity', 'discount', 'profit']
print(df[numeric_columns].describe())

print("\n"+ "=" * 60 )
print("             FINAL DATA QUALITY CHECK")
print("=" * 60)
print(f"Total Rows      : {df.shape[0]}")
print(f"Total Columns   : {df.shape[1]}")
print(f"Total Duplicates: {df.duplicated().sum()}")
print("\nMissing Values Breakdown:")
print(df.isnull().sum())

output_dir = r"F:\Data Analytices\Project_2_Sales_ETL_Pipeline\Data\cleaned"
os.makedirs(output_dir, exist_ok=True) # Creates folder if not exists
output_path = os.path.join(output_dir, "superstore_cleaned.csv")

df.to_csv(output_path, index=False)
print("\n" + "=" * 60)
print(f"✅ Cleaned dataset saved successfully at:\n'{output_path}'")
print("=" * 60)