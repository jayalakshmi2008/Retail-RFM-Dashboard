# ==========================================
# PHASE 4: CUSTOMER RFM ANALYSIS
# RETAIL MARKET BASKET AND CUSTOMER RFM
# ==========================================


# STEP 1: Import required library

import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import os


# STEP 2: Load the cleaned customer dataset

df = pd.read_csv("cleaned_customer_retail.csv")

# Convert InvoiceDate into datetime format
df["InvoiceDate"] = pd.to_datetime(df["InvoiceDate"])

print("Customer Dataset Loaded Successfully!")
print("Dataset Shape:", df.shape)


# STEP 3: Calculate the reference date

# Take one day after the latest purchase date
reference_date = df["InvoiceDate"].max() + pd.Timedelta(days=1)

print("\nReference Date:", reference_date)


# STEP 4: Calculate RFM values for every customer

rfm = df.groupby("CustomerID").agg(

    Recency=("InvoiceDate",
             lambda x: (reference_date - x.max()).days),

    Frequency=("InvoiceNo", "nunique"),

    Monetary=("Revenue", "sum")

)

print("\nRFM VALUES:")
print(rfm.head())


# STEP 5: Calculate RFM scores

# Recency:
# Lower recency means a more recent purchase.
# Therefore, lower recency gets a higher score.

rfm["R_Score"] = pd.qcut(
    rfm["Recency"].rank(method="first"),
    q=4,
    labels=[4, 3, 2, 1]
)


# Frequency:
# Higher frequency means more purchases.
# Therefore, higher frequency gets a higher score.

rfm["F_Score"] = pd.qcut(
    rfm["Frequency"].rank(method="first"),
    q=4,
    labels=[1, 2, 3, 4]
)


# Monetary:
# Higher monetary value means more spending.
# Therefore, higher spending gets a higher score.

rfm["M_Score"] = pd.qcut(
    rfm["Monetary"].rank(method="first"),
    q=4,
    labels=[1, 2, 3, 4]
)


# Convert scores into integers

rfm["R_Score"] = rfm["R_Score"].astype(int)
rfm["F_Score"] = rfm["F_Score"].astype(int)
rfm["M_Score"] = rfm["M_Score"].astype(int)


# STEP 6: Calculate combined RFM score

rfm["RFM_Score"] = (
    rfm["R_Score"].astype(str)
    + rfm["F_Score"].astype(str)
    + rfm["M_Score"].astype(str)
)

print("\nRFM SCORES:")
print(rfm.head())


# STEP 7: Customer segmentation

def segment_customer(row):

    if (
        row["R_Score"] >= 4
        and row["F_Score"] >= 4
        and row["M_Score"] >= 4
    ):
        return "Champions"

    elif row["R_Score"] >= 3 and row["F_Score"] >= 3:
        return "Loyal Customers"

    elif row["R_Score"] >= 4 and row["F_Score"] <= 2:
        return "New / Promising"

    elif row["R_Score"] <= 2 and row["F_Score"] >= 3:
        return "At Risk"

    elif row["R_Score"] <= 2 and row["F_Score"] <= 2:
        return "Hibernating"

    else:
        return "Potential Loyalists"


# Apply segmentation to every customer

rfm["Customer_Segment"] = rfm.apply(
    segment_customer,
    axis=1
)


# STEP 8: Display customer segments

print("\nCUSTOMER SEGMENTATION:")
print(rfm["Customer_Segment"].value_counts())


# STEP 9: Save RFM results

rfm.to_csv("rfm_customers.csv")

print("\nRFM DATA SAVED SUCCESSFULLY!")


# STEP 10: Create customer segment visualization

os.makedirs("visualizations", exist_ok=True)

sns.set_theme(style="whitegrid")

segment_counts = rfm["Customer_Segment"].value_counts()

plt.figure(figsize=(10, 6))

sns.barplot(
    x=segment_counts.index,
    y=segment_counts.values
)

plt.title("Customer Segmentation Using RFM Analysis")
plt.xlabel("Customer Segment")
plt.ylabel("Number of Customers")

plt.xticks(rotation=30)
plt.tight_layout()

plt.savefig(
    "visualizations/rfm_customer_segments.png",
    dpi=300
)

plt.show()


# STEP 11: Final output

print("\n====================================")
print("PHASE 4 COMPLETED SUCCESSFULLY!")
print("RFM Analysis Completed.")
print("Customer Segments Created.")
print("RFM Results Saved.")
print("====================================")
