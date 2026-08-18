import pandas as pd 
import os

file_path = r"F:\Data Analytices\Project_2_Sales_ETL_Pipeline\Data\raw\Superstore.csv"
df = pd.read_csv(file_path, encoding="latin1")

print("="*50)
print("SALES ETL PIPELINE - DAY 1")
print("="*50)

print("\nDataset Loaded Successfully!")

print("\nFirst 5 Rows:")
print(df.head())
print(df.shape)
print(df.info())
print(df.columns.tolist())
print(df.dtypes)
print(df.isnull().sum())
