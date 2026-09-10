import pandas as pd
import matplotlib.pyplot as plt

from sklearn.model_selection import train_test_split
from sklearn.tree import DecisionTreeClassifier
from sklearn.metrics import confusion_matrix, ConfusionMatrixDisplay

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

# Train Decision Tree
model = DecisionTreeClassifier(random_state=42)
model.fit(X_train, y_train)

# Predictions
y_pred = model.predict(X_test)

# Confusion matrix
cm = confusion_matrix(y_test, y_pred)

# Display
display = ConfusionMatrixDisplay(
    confusion_matrix=cm,
    display_labels=model.classes_
)

display.plot(
    xticks_rotation=45
)

plt.title("Decision Tree - Appliance Classification")
plt.tight_layout()
plt.show()