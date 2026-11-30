import pandas as pd
import numpy as np

# STEP 1: Load Original Dataset

df = pd.read_excel("Online Retail.xlsx")

print("ORIGINAL DATASET")
print("Original Shape:", df.shape)


# STEP 2: Remove Duplicate Records

df = df.drop_duplicates()

print("\nAfter Removing Duplicates:")
print(df.shape)


# STEP 3: Remove Cancelled Invoices

df = df[
    ~df["InvoiceNo"].astype(str).str.startswith("C")
]


# STEP 4: Remove Invalid Quantities

df = df[df["Quantity"] > 0]


# STEP 5: Remove Invalid Prices

df = df[df["UnitPrice"] > 0]


# STEP 6: Remove Missing Product Descriptions

df = df.dropna(subset=["Description"])


# STEP 7: Convert InvoiceDate into Datetime

df["InvoiceDate"] = pd.to_datetime(
    df["InvoiceDate"]
)


# STEP 8: Create Revenue Column

df["Revenue"] = (
    df["Quantity"] * df["UnitPrice"]
)


# STEP 9: Save General Cleaned Dataset

df.to_csv(
    "cleaned_retail.csv",
    index=False
)


# STEP 10: Create Customer Analysis Dataset

customer_df = df.dropna(
    subset=["CustomerID"]
).copy()

customer_df["CustomerID"] = (
    customer_df["CustomerID"].astype(int)
)


# STEP 11: Save Customer Dataset

customer_df.to_csv(
    "cleaned_customer_retail.csv",
    index=False
)


# STEP 12: Display Final Results

print("\nDATA CLEANING COMPLETED!")

print("General Cleaned Dataset:", df.shape)

print("Customer Dataset:", customer_df.shape)

print("\nRemaining Missing Values:")
print(customer_df.isnull().sum())

print("\nTotal Revenue:")
print(customer_df["Revenue"].sum())