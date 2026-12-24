import os
import pandas as pd
import numpy as np
import joblib

from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score, classification_report


# Project folders
BASE_DIR = os.path.dirname(os.path.abspath(__file__))

DATASET_PATH = os.path.join(
    BASE_DIR, "dataset", "transaction.csv"
)

MODEL_PATH = os.path.join(
    BASE_DIR, "models", "fraud_model.pkl"
)


# Create sample dataset if CSV is empty
if not os.path.exists(DATASET_PATH) or os.path.getsize(DATASET_PATH) == 0:

    print("Creating sample dataset...")

    np.random.seed(42)

    size = 5000

    amount = np.random.uniform(100, 50000, size)
    hour = np.random.randint(0, 24, size)
    distance = np.random.uniform(0, 1000, size)
    new_device = np.random.randint(0, 2, size)
    failed_attempts = np.random.randint(0, 6, size)

    fraud_probability = (
        (amount > 30000).astype(int) * 0.25
        + (hour < 5).astype(int) * 0.20
        + (distance > 500).astype(int) * 0.20
        + new_device * 0.20
        + (failed_attempts > 2).astype(int) * 0.15
    )

    fraud = (
        np.random.random(size) < fraud_probability
    ).astype(int)

    df = pd.DataFrame({
        "amount": amount,
        "hour": hour,
        "distance": distance,
        "new_device": new_device,
        "failed_attempts": failed_attempts,
        "is_fraud": fraud
    })

    os.makedirs(os.path.dirname(DATASET_PATH), exist_ok=True)
    df.to_csv(DATASET_PATH, index=False)

    print("Dataset created successfully!")


# Load dataset
df = pd.read_csv(DATASET_PATH)

features = [
    "amount",
    "hour",
    "distance",
    "new_device",
    "failed_attempts"
]

target = "is_fraud"

# Check dataset columns
if not all(col in df.columns for col in features + [target]):
    raise ValueError("Dataset columns are incorrect!")

X = df[features]
y = df[target]

# Split dataset
X_train, X_test, y_train, y_test = train_test_split(
    X, y,
    test_size=0.20,
    random_state=42,
    stratify=y
)

# Train Machine Learning model
model = RandomForestClassifier(
    n_estimators=100,
    random_state=42,
    class_weight="balanced"
)

model.fit(X_train, y_train)

# Test model
predictions = model.predict(X_test)

accuracy = accuracy_score(y_test, predictions)

print("\nModel Training Completed!")
print("Accuracy:", round(accuracy * 100, 2), "%")

print("\nClassification Report:")
print(classification_report(y_test, predictions))

# Save trained model
os.makedirs(os.path.dirname(MODEL_PATH), exist_ok=True)

joblib.dump(model, MODEL_PATH)

print("\nModel saved successfully!")
print("Location:", MODEL_PATH)