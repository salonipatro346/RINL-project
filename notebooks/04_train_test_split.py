import pandas as pd
from sklearn.model_selection import train_test_split

# Load dataset
file_path = "dataset/PMU-Based Residential Appliance Dataset (USPCASE, NUST).csv"
df = pd.read_csv(file_path)

# Features
X = df[
    [
        "Aggregated Power",
        "Voltage",
        "Current",
        "Power"
    ]
]

# Target
y = df["Appliance"]

# Split dataset
X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.20,
    random_state=42,
    stratify=y
)

print("Training data:", X_train.shape)
print("Testing data:", X_test.shape)

print("\nTraining labels:", y_train.shape)
print("Testing labels:", y_test.shape)