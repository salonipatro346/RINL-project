import pandas as pd
import joblib
import os

from sklearn.model_selection import train_test_split
from sklearn.tree import DecisionTreeClassifier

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

# Split data
X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.20,
    random_state=42,
    stratify=y
)

# Train model
model = DecisionTreeClassifier(random_state=42)
model.fit(X_train, y_train)

# Create models folder if it doesn't exist
os.makedirs("models", exist_ok=True)

# Save model
joblib.dump(model, "models/decision_tree_model.pkl")

print("Model trained successfully.")
print("Model saved to: models/decision_tree_model.pkl")