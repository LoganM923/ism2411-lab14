# 1. Filling missing values feels the most ambiguous. I would want to know why the data is missing before deciding what to do.

# 2. I could explain my decisions better by adding why I filled missing quantities, removed duplicates and removed unusual values.

# 3. I was surprised to see quantities of 9999 because they seemed unrealistic for normal sales.


import pandas as pd

# Exercise 1: Load and inspect the messy sales data
df = pd.read_csv("data/messy_sales.csv")

print("Original Data Information:")
print(df.info())

print("\nMissing Values:")
print(df.isnull().sum())

# Data quality issues observed:
# 1. Customer ID has 362 missing values (7.54%).
# 2. Unit Price is stored as str instead of float.
# 3. Order Date is stored as str instead of datetime.
# 4. Quantity Sold has 94 missing values (1.96%).
# 5. Region has 111 missing values (2.31%).


# Exercise 2: Standardize column names
df.columns = (
    df.columns
    .str.strip()
    .str.lower()
    .str.replace(" ", "_")
)

print("\nStandardized Column Names:")
print(df.columns.tolist())

print("\nUpdated Data Information:")
print(df.info())

# Exercise 3: Handle Missing Values

df["quantity_sold"] = df["quantity_sold"].fillna(
    df["quantity_sold"].median()
)

df = df.dropna(subset=["order_id", "order_date"])

print("\nMissing Values After Exercise 3:")
print(df.isnull().sum())

print("\nUpdated Dataset Shape:")
print(df.shape)

# Exercise 4: Fix Data Types and Calculate Revenue

df["order_date"] = pd.to_datetime(df["order_date"], errors="coerce")

df["unit_price"] = pd.to_numeric(
    df["unit_price"].astype(str)
    .str.replace("$", "", regex=False)
    .str.replace(",", "", regex=False)
    .str.strip(),
    errors="coerce"
)

df["revenue"] = df["unit_price"] * df["quantity_sold"]

print("\nUpdated Data Types:")
print(df.dtypes)

print("\nUpdated Dataset:")
print(df.head())

# Exercise 5: Find and Remove Duplicates

print("\nNumber of Duplicate Rows:")
print(df.duplicated().sum())

df = df.drop_duplicates()

print("\nDuplicates After Cleaning:")
print(df.duplicated().sum())

print("\nUpdated Dataset Shape:")
print(df.shape)

# Exercise 6: Identify and Remove Outliers

print("\nStatistical Summary:")
print(df.describe())

df = df[df["quantity_sold"] != 9999]

print("\nDataset Shape After Removing Outliers:")
print(df.shape)

print("\nUpdated Statistical Summary:")
print(df.describe())

# Exercise 7: Save the Cleaned Dataset

df.to_csv("data/clean_sales.csv", index=False)

print("\nCleaned Dataset Saved Successfully!")

print("\nFinal Dataset Information:")
print(df.info())