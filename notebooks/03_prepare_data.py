import pandas as pd

# Load dataset
file_path = "dataset/PMU-Based Residential Appliance Dataset (USPCASE, NUST).csv"
df = pd.read_csv(file_path)

# Select input features
X = df[
    [
        "Aggregated Power",
        "Voltage",
        "Current",
        "Power"
    ]
]

# Select target
y = df["Appliance"]

# Display results
print("Features (X):")
print(X.head())

print("\nTarget (y):")
print(y.head())

print("\nFeature shape:", X.shape)
print("Target shape:", y.shape)

print("\nNumber of appliance classes:", y.nunique())

print("\nAppliance classes:")
print(y.unique())