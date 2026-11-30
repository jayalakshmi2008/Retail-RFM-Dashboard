# ==========================================
# PHASE 3: EXPLORATORY DATA ANALYSIS (EDA)
# RETAIL MARKET BASKET AND CUSTOMER RFM
# ==========================================

# STEP 1: Import required libraries

import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import os


# STEP 2: Load the cleaned retail dataset

df = pd.read_csv("cleaned_retail.csv")

# Convert InvoiceDate into datetime format
df["InvoiceDate"] = pd.to_datetime(df["InvoiceDate"])

print("Dataset Loaded Successfully!")
print("Dataset Shape:", df.shape)


# STEP 3: Create a folder to save graphs

os.makedirs("visualizations", exist_ok=True)

# Set graph style
sns.set_theme(style="whitegrid")


# ==========================================
# GRAPH 1: MONTHLY REVENUE TREND
# ==========================================

# Extract month from InvoiceDate
df["Month"] = df["InvoiceDate"].dt.to_period("M")

# Calculate monthly revenue
monthly_revenue = df.groupby("Month")["Revenue"].sum()

print("\nMONTHLY REVENUE:")
print(monthly_revenue)

# Draw graph
plt.figure(figsize=(12, 6))

monthly_revenue.plot(
    kind="line",
    marker="o",
    linewidth=2
)

plt.title("Monthly Revenue Trend")
plt.xlabel("Month")
plt.ylabel("Revenue (£)")
plt.xticks(rotation=45)
plt.grid(True)
plt.tight_layout()

# Save graph
plt.savefig("visualizations/monthly_revenue.png", dpi=300)

plt.show()


# ==========================================
# GRAPH 2: TOP 10 SELLING PRODUCTS
# ==========================================

# Calculate total quantity sold for each product
top_products = (
    df.groupby("Description")["Quantity"]
    .sum()
    .sort_values(ascending=False)
    .head(10)
)

print("\nTOP 10 SELLING PRODUCTS:")
print(top_products)

# Draw graph
plt.figure(figsize=(12, 7))

sns.barplot(
    x=top_products.values,
    y=top_products.index
)

plt.title("Top 10 Selling Products")
plt.xlabel("Total Quantity Sold")
plt.ylabel("Product Name")
plt.tight_layout()

# Save graph
plt.savefig("visualizations/top_10_products.png", dpi=300)

plt.show()


# ==========================================
# GRAPH 3: TOP 10 COUNTRIES BY REVENUE
# ==========================================

# Calculate revenue for each country
country_revenue = (
    df.groupby("Country")["Revenue"]
    .sum()
    .sort_values(ascending=False)
    .head(10)
)

print("\nTOP 10 COUNTRIES BY REVENUE:")
print(country_revenue)

# Draw graph
plt.figure(figsize=(12, 7))

sns.barplot(
    x=country_revenue.values,
    y=country_revenue.index
)

plt.title("Top 10 Countries by Revenue")
plt.xlabel("Revenue (£)")
plt.ylabel("Country")
plt.tight_layout()

# Save graph
plt.savefig("visualizations/country_revenue.png", dpi=300)

plt.show()


# ==========================================
# GRAPH 4: CUSTOMER DISTRIBUTION BY COUNTRY
# ==========================================

# Load dataset containing valid CustomerIDs
customer_df = pd.read_csv("cleaned_customer_retail.csv")

# Count unique customers in each country
country_customers = (
    customer_df.groupby("Country")["CustomerID"]
    .nunique()
    .sort_values(ascending=False)
    .head(10)
)

print("\nTOP 10 COUNTRIES BY CUSTOMER COUNT:")
print(country_customers)

# Draw graph
plt.figure(figsize=(12, 7))

sns.barplot(
    x=country_customers.values,
    y=country_customers.index
)

plt.title("Customer Distribution by Country")
plt.xlabel("Number of Customers")
plt.ylabel("Country")
plt.tight_layout()

# Save graph
plt.savefig("visualizations/customer_distribution.png", dpi=300)

plt.show()


# ==========================================
# GRAPH 5: MOST FREQUENTLY PURCHASED PRODUCTS
# ==========================================

# Count how many different invoices contain each product
product_frequency = (
    df.groupby("Description")["InvoiceNo"]
    .nunique()
    .sort_values(ascending=False)
    .head(10)
)

print("\nMOST FREQUENTLY PURCHASED PRODUCTS:")
print(product_frequency)

# Draw graph
plt.figure(figsize=(12, 7))

sns.barplot(
    x=product_frequency.values,
    y=product_frequency.index
)

plt.title("Top 10 Frequently Purchased Products")
plt.xlabel("Number of Invoices")
plt.ylabel("Product Name")
plt.tight_layout()

# Save graph
plt.savefig("visualizations/frequent_products.png", dpi=300)

plt.show()


# ==========================================
# GRAPH 6: REVENUE DISTRIBUTION PER INVOICE
# ==========================================

# Calculate total revenue for each invoice
invoice_revenue = df.groupby("InvoiceNo")["Revenue"].sum()

print("\nINVOICE REVENUE SUMMARY:")
print(invoice_revenue.describe())

# Draw histogram
plt.figure(figsize=(10, 6))

sns.histplot(
    invoice_revenue,
    bins=50,
    kde=True
)

plt.title("Distribution of Revenue per Invoice")
plt.xlabel("Invoice Revenue (£)")
plt.ylabel("Number of Invoices")
plt.tight_layout()

# Save graph
plt.savefig("visualizations/revenue_distribution.png", dpi=300)

plt.show()


# ==========================================
# PHASE 3 COMPLETED
# ==========================================

print("\n====================================")
print("PHASE 3 COMPLETED SUCCESSFULLY!")
print("All 6 graphs have been generated.")
print("Check the visualizations folder.")
print("====================================")