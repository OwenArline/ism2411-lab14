# ISM2411 - Lab 14: Clean a Messy Sales CSV
# Owen Arline

# Self-Assessment 1:
# I think filling missing values is the most ambiguous decision
# because replacing missing values with an average can affect
# the accuracy of the data. I would want to know why the values
# are missing and whether the original values can be recovered.

# Self-Assessment 2:
# My comments explain why I made each cleaning decision.
# For example, I removed placeholder quantities because they
# artificially inflated revenue. I retained negative revenue
# because it represents customer returns.

# Self-Assessment 3:
# I was surprised by how much three placeholder quantities
# affected the average quantity sold. Removing them reduced
# the average from 11.56 to 5.17. This showed me how a small
# number of incorrect values can distort an entire dataset.

import pandas as pd

# Exercise 1: Inspect the dataset

df = pd.read_csv("data/messy_sales.csv")

print("Dataset shape:")
print(df.shape)

print("\nFirst five rows:")
print(df.head())

print("\nData types:")
print(df.dtypes)

print("\nMissing values:")
print(df.isna().sum())

print("\nDuplicate rows:")
print(df.duplicated().sum())

df.info()

# Data quality issues:
# Order ID has 31 missing values.
# Order Date has 25 missing values.
# Region has 111 missing values.
# Quantity Sold has 94 missing values.
# Customer ID has 362 missing values.
# Unit Price is stored as a string instead of a float.
# The dataset contains 48 duplicate rows.

# Exercise 2: Standardize column names

df.columns = df.columns.str.lower().str.replace(" ", "_")

print("\nUpdated column names:")
print(df.columns.tolist())

# Exercise 3: Handle missing values

print("\nShape before handling missing values:")
print(df.shape)

# Fill missing quantities with the mean quantity sold.
# This preserves records that are missing numerical values.
df["quantity_sold"] = df["quantity_sold"].fillna(
    df["quantity_sold"].mean()
)

# Drop rows missing order IDs or order dates.
# These fields are essential for identifying and tracking orders.
df = df.dropna(subset=["order_id", "order_date"])

print("\nShape after handling missing values:")
print(df.shape)

print("\nRemaining missing values:")
print(df.isna().sum())

# Exercise 4: Fix data types

# Convert order dates to datetime
df["order_date"] = pd.to_datetime(
    df["order_date"], errors="coerce"
)

print("\nInvalid dates:")
print(df["order_date"].isna().sum())

# Remove dollar signs and commas, then convert to float
df["unit_price"] = df["unit_price"].str.replace(
    "$", "", regex=False
).str.replace(",", "", regex=False).astype(float)

# Convert quantity sold to integer
df["quantity_sold"] = df["quantity_sold"].astype(int)

# Calculate revenue
df["revenue"] = (
    df["unit_price"] * df["quantity_sold"]
).round(2)

print("\nUpdated data types:")
print(df.dtypes)

print("\nFirst five cleaned rows:")
print(df.head())

# Exercise 5: Check duplicates

print("\nDuplicate rows before removal:")
print(df.duplicated().sum())

# Remove duplicate records
df = df.drop_duplicates()

print("\nShape after removing duplicates:")
print(df.shape)

print("\nRemaining duplicate rows:")
print(df.duplicated().sum())

# Exercise 6: Describe

print("\nSummary statistics before removing outliers:")
print(df.describe().to_string())

# Suspicious statistic 1:
# A maximum quantity of 9999 is a data entry placeholder.
# Keeping these records would artificially inflate revenue.

# Suspicious statistic 2:
# Negative revenue may appear unusual, but it represents
# customer returns and money refunded to customers.
# These records should be retained for accurate revenue totals.

print("\nPlaceholder quantities:")
print((df["quantity_sold"] == 9999).sum())

# Remove placeholder quantities
df = df[df["quantity_sold"] != 9999].copy()

print("\nSummary statistics after removing outliers:")
print(df.describe().to_string())

print("\nUpdated dataset shape:")
print(df.shape)

# Exercise 7: Save

# Export cleaned data without the DataFrame index
df.to_csv("data/clean_sales.csv", index=False)

print("\nCleaned CSV saved successfully.")

# Reload the CSV and inspect data types
reloaded = pd.read_csv("data/clean_sales.csv")

print("\nReloaded data types:")
reloaded.info()

# Reload again with dates parsed correctly
reloaded = pd.read_csv(
    "data/clean_sales.csv",
    parse_dates=["order_date"]
)

print("\nData types after parsing dates:")
reloaded.info()

print("\nFinal dataset shape:")
print(reloaded.shape)