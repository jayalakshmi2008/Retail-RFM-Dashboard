# Retail Market Basket & Customer RFM Dashboard

## Project Overview

The **Retail Market Basket & Customer RFM Dashboard** is a data analytics project developed using Python. It analyzes retail transaction data to understand customer purchasing behaviour, identify valuable customers, and discover frequently purchased products.

The project uses RFM Analysis and Market Basket Analysis to generate meaningful business insights and presents the results through an interactive dashboard.

## Objectives

- Analyze retail sales and customer transaction data.
- Identify valuable and loyal customers using RFM analysis.
- Segment customers based on their purchasing behaviour.
- Discover frequently purchased products.
- Identify relationships between products using Market Basket Analysis.
- Visualize important business insights through an interactive dashboard.

## Dataset

**Dataset Name:** Online Retail Dataset

**Source:** UCI Machine Learning Repository

**Dataset Link:** https://archive.ics.uci.edu/dataset/352/online+retail

The dataset contains online retail transactions with details such as:

- Invoice Number
- Product Description
- Quantity
- Invoice Date
- Unit Price
- Customer ID
- Country

## Technologies Used

- **Python:** Main programming language.
- **Pandas:** Data cleaning and manipulation.
- **NumPy:** Numerical calculations.
- **Matplotlib:** Data visualization.
- **Seaborn:** Statistical data visualization.
- **Streamlit:** Interactive dashboard development.
- **MLxtend:** Market Basket Analysis and association rules.

## Project Modules

### 1. Data Collection
Collected the Online Retail dataset from the UCI Machine Learning Repository.

### 2. Data Cleaning
- Removed duplicate records.
- Handled missing values.
- Removed invalid transactions.
- Prepared the dataset for analysis.

### 3. Exploratory Data Analysis (EDA)
Analyzed sales trends, customer behaviour, product performance, and transaction patterns using visualizations.

### 4. RFM Analysis
RFM stands for:

- **Recency:** How recently a customer purchased.
- **Frequency:** How frequently a customer purchased.
- **Monetary:** How much money a customer spent.

Customers are classified into different segments such as Champions, Loyal Customers, At Risk, Hibernating, New Customers, and Potential Loyalists.

### 5. Market Basket Analysis
Used association rule mining to discover products that are frequently purchased together.

The analysis uses:
- Support
- Confidence
- Lift

### 6. Interactive Dashboard
Developed a Streamlit dashboard to display customer segments, sales insights, product relationships, and analytical visualizations.

## Installation and Execution

### Step 1: Clone the Repository

```bash
git clone https://github.com/jayalakshmi2008/Retail-RFM-Dashboard/tree/main
```

### Step 2: Open the Project Folder

```bash
cd retail_RFM_dashboard
```

### Step 3: Install Required Libraries

```bash
pip install -r requirements.txt
```

### Step 4: Run the Dashboard

```bash
python -m streamlit run app.py
```

The dashboard will open in your web browser.

## Expected Outcomes

- Better understanding of customer purchasing patterns.
- Identification of high-value customers.
- Customer segmentation using RFM analysis.
- Discovery of frequently purchased product combinations.
- Improved understanding of retail sales performance.
- Interactive visualization of business insights.

## Applications

- Retail business analysis.
- Customer relationship management.
- Marketing strategy development.
- Product recommendation systems.
- Sales and inventory planning.

## Conclusion

The Retail Market Basket & Customer RFM Dashboard helps transform raw retail transaction data into meaningful business insights. By combining RFM Analysis and Market Basket Analysis, the project helps businesses understand their customers, improve marketing strategies, and make better data-driven decisions.

## Author

**Project Title:** Retail Market Basket & Customer RFM Dashboard

**Branch:** CSE – Artificial Intelligence and Machine Learning

**Programming Language:** Python
