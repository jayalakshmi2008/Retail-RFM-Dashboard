import pandas as pd
import numpy as np

# Load dataset
df = pd.read_excel("Online Retail.xlsx")

# 1. Dataset dimensions
print("Dataset Shape:", df.shape)

# 2. Column names
print("\nColumns:")
print(df.columns.tolist())

# 3. Data types
print("\nData Types:")
print(df.dtypes)

# 4. Missing values
print("\nMissing Values:")
print(df.isnull().sum())

# 5. Duplicate records
print("\nDuplicate Records:")
print(df.duplicated().sum())

# 6. Unique customers
print("\nUnique Customers:")
print(df["CustomerID"].nunique())

# 7. Unique products
print("\nUnique Products:")
print(df["StockCode"].nunique())

# 8. Unique countries
print("\nUnique Countries:")
print(df["Country"].nunique())

# 9. Unique invoices
print("\nUnique Invoices:")
print(df["InvoiceNo"].nunique())

# 10. Statistical summary
print("\nStatistical Summary:")
print(df.describe())