import pandas as pd

# Load the dataset
file_path = "dataset/PMU-Based Residential Appliance Dataset (USPCASE, NUST).csv"

df = pd.read_csv(file_path)

# Display basic information
print("Dataset loaded successfully!")
print("Number of rows:", len(df))
print("Number of columns:", len(df.columns))

print("\nColumn names:")
print(df.columns.tolist())

print("\nFirst 5 rows:")
print(df.head())    