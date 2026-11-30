# ==========================================================
# PHASE 5: MARKET BASKET ANALYSIS USING APRIORI ALGORITHM
# PROJECT: RETAIL MARKET BASKET & CUSTOMER RFM DASHBOARD
# ==========================================================


# STEP 1: IMPORT REQUIRED LIBRARIES

import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import os

from mlxtend.preprocessing import TransactionEncoder
from mlxtend.frequent_patterns import apriori
from mlxtend.frequent_patterns import association_rules


# STEP 2: LOAD CLEANED DATASET

df = pd.read_csv("cleaned_retail.csv")

print("DATASET LOADED SUCCESSFULLY!")
print("Original Dataset Shape:", df.shape)


# STEP 3: SELECT UNITED KINGDOM TRANSACTIONS

# We initially analyse UK transactions to reduce
# the dataset size and focus on one major market.

df = df[df["Country"] == "United Kingdom"].copy()

print("\nUK DATASET SHAPE:", df.shape)


# STEP 4: REMOVE NON-PRODUCT RECORDS

# Remove entries that are not ordinary retail products.

non_product_pattern = (
    r"POSTAGE|CARRIAGE|MANUAL|BANK CHARGES|ADJUSTMENT"
)

df = df[
    ~df["Description"].str.contains(
        non_product_pattern,
        case=False,
        na=False
    )
].copy()

# Remove extra spaces from product descriptions.

df["Description"] = df["Description"].str.strip()

# Remove records without invoice numbers or descriptions.

df = df.dropna(subset=["InvoiceNo", "Description"])


# STEP 5: PREPARE TRANSACTION DATA

# Group products according to their invoice number.
# Each invoice represents one transaction.

transactions = (
    df.groupby("InvoiceNo")["Description"]
    .apply(lambda products: list(set(products)))
    .tolist()
)

print("\nTRANSACTION DATA PREPARED!")
print("Total Transactions:", len(transactions))


# STEP 6: CONVERT TRANSACTIONS INTO BASKET MATRIX

# TransactionEncoder converts product lists into
# True/False values.

encoder = TransactionEncoder()

encoded_array = encoder.fit(transactions).transform(
    transactions,
    sparse=True
)

# Create a DataFrame from encoded transactions.

basket = pd.DataFrame.sparse.from_spmatrix(
    encoded_array,
    columns=encoder.columns_
)

print("\nBASKET MATRIX CREATED SUCCESSFULLY!")
print("Basket Matrix Shape:", basket.shape)

print("\nFIRST FIVE TRANSACTIONS:")
print(basket.head())


# STEP 7: APPLY APRIORI ALGORITHM

# min_support = 0.01 means an item combination
# must appear in at least 1% of transactions.

frequent_itemsets = apriori(
    basket,
    min_support=0.01,
    use_colnames=True,
    low_memory=True,
    max_len=3
)

print("\nFREQUENT ITEMSETS:")
print(frequent_itemsets.head(10))

print("\nTOTAL FREQUENT ITEMSETS:", len(frequent_itemsets))


# STEP 8: GENERATE ASSOCIATION RULES

if frequent_itemsets.empty:

    print("\nNO FREQUENT ITEMSETS FOUND.")
    print("Try reducing the minimum support value.")

else:

    rules = association_rules(
        frequent_itemsets,
        metric="confidence",
        min_threshold=0.30
    )

    print("\nASSOCIATION RULES GENERATED!")
    print("Total Association Rules:", len(rules))


    # STEP 9: SORT RULES ACCORDING TO LIFT

    if rules.empty:

        print("\nNO ASSOCIATION RULES FOUND.")
        print("Try reducing the confidence threshold.")

    else:

        rules = rules.sort_values(
            by="lift",
            ascending=False
        )


        # STEP 10: CONVERT PRODUCT SETS INTO READABLE TEXT

        rules["antecedents"] = rules["antecedents"].apply(
            lambda x: ", ".join(sorted(list(x)))
        )

        rules["consequents"] = rules["consequents"].apply(
            lambda x: ", ".join(sorted(list(x)))
        )


        # STEP 11: DISPLAY TOP 10 ASSOCIATION RULES

        print("\nTOP 10 ASSOCIATION RULES:")

        print(
            rules[
                [
                    "antecedents",
                    "consequents",
                    "support",
                    "confidence",
                    "lift"
                ]
            ].head(10).to_string(index=False)
        )


        # STEP 12: SAVE FREQUENT ITEMSETS

        frequent_itemsets_to_save = frequent_itemsets.copy()

        frequent_itemsets_to_save["itemsets"] = (
            frequent_itemsets_to_save["itemsets"].apply(
                lambda x: ", ".join(sorted(list(x)))
            )
        )

        frequent_itemsets_to_save.to_csv(
            "frequent_itemsets.csv",
            index=False
        )


        # STEP 13: SAVE ASSOCIATION RULES

        rules.to_csv(
            "association_rules.csv",
            index=False
        )

        print("\nRESULTS SAVED SUCCESSFULLY!")
        print("frequent_itemsets.csv created.")
        print("association_rules.csv created.")


        # STEP 14: VISUALIZE TOP 10 ASSOCIATION RULES

        top_rules = rules.head(10).copy()

        top_rules["Rule"] = (
            top_rules["antecedents"]
            + " -> "
            + top_rules["consequents"]
        )

        # Create visualization folder if it does not exist.

        os.makedirs("visualizations", exist_ok=True)

        sns.set_theme(style="whitegrid")

        plt.figure(figsize=(12, 8))

        sns.barplot(
            data=top_rules,
            x="lift",
            y="Rule"
        )

        plt.title(
            "Top 10 Product Association Rules",
            fontsize=16
        )

        plt.xlabel("Lift")
        plt.ylabel("Product Association")

        plt.tight_layout()

        plt.savefig(
            "visualizations/top_10_association_rules.png",
            dpi=300
        )

        plt.show()


# STEP 15: DISPLAY COMPLETION MESSAGE

print("\n==============================================")
print("PHASE 5 COMPLETED!")
print("MARKET BASKET ANALYSIS FINISHED.")
print("APRIORI ALGORITHM EXECUTED.")
print("==============================================")