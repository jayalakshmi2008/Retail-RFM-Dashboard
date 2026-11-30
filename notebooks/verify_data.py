import pandas as pd

df = pd.read_csv("cleaned_retail.csv")

print("FINAL DATA VERIFICATION")

print("\nShape:")
print(df.shape)

print("\nMissing Values:")
print(df.isnull().sum())

print("\nDuplicate Records:")
print(df.duplicated().sum())

print("\nNegative Quantities:")
print((df["Quantity"] < 0).sum())

print("\nInvalid Prices:")
print((df["UnitPrice"] <= 0).sum())

print("\nRevenue:")
print(df["Revenue"].sum())