import pandas as pd

# CSV file load karna
data = pd.read_csv("data/rental_data.csv")

# First 5 rows show karna
print("\nFirst 5 Rows:")
print(data.head())

# Dataset information
print("\nDataset Info:")
print(data.info())

# Average rent
print("\nAverage Rent:")
print(data["Rent"].mean())

# Average rent by location
print("\nAverage Rent by Location:")
print(data.groupby("Location")["Rent"].mean())

# BHK distribution
print("\nBHK Distribution:")
print(data["BHK"].value_counts())

# Furnishing distribution
print("\nFurnishing Distribution:")
print(data["Furnishing"].value_counts())