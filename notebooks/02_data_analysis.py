import pandas as pd

file_path = "dataset/PMU-Based Residential Appliance Dataset (USPCASE, NUST).csv"

df = pd.read_csv(file_path)

print("Dataset Shape:", df.shape)

print("\nAppliance Classes:")
print(df["Appliance"].value_counts())

print("\nMissing Values:")
print(df.isnull().sum())

print("\nData Types:")
print(df.dtypes)

print("\nBasic Statistics:")
print(df.describe())