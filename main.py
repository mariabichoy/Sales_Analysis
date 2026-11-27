
import pandas as pd
import json
import os

# Load CSV file
csv_path = "data/sales.csv"
df = pd.read_csv(csv_path)

# Display dataset
print("Sales Dataset:")
print(df.head())

# Dataset information
print("\nDataset Information:")
print(df.info())

# Check missing values
print("\nMissing Values:")
print(df.isnull().sum())

# Basic statistics
print("\nSales Statistics:")
print(df.describe())

# Total sales
print("\nTotal Sales:")
print(df.select_dtypes(include="number").sum())
