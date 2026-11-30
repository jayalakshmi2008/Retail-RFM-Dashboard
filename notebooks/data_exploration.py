import pandas as pd

# Step 1: Load the Excel dataset

df = pd.read_excel("Online Retail.xlsx")

# Step 2: Display first 5 records

print("\nFIRST FIVE RECORDS")

print(df.head())

# Step 3: Display number of rows and columns

print("\nDATASET SHAPE")

print(df.shape)

# Step 4: Display column names

print("\nCOLUMN NAMES")

print(df.columns)

# Step 5: Display dataset information

print("\nDATASET INFORMATION")

print(df.info())

# Step 6: Check missing values

print("\nMISSING VALUES")

print(df.isnull().sum())

# Step 7: Display statistical information

print("\nSTATISTICAL SUMMARY")

print(df.describe())
