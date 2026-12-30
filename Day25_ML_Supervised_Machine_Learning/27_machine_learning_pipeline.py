
import pandas as pd

from sklearn.compose import ColumnTransformer
from sklearn.preprocessing import OneHotEncoder, StandardScaler
from sklearn.pipeline import Pipeline
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score

# Create dataset
data = {
    "Age": [25, 30, 35, 28, 40, 22, 45, 32, 27, 38,
            24, 42, 31, 29, 36, 26, 39, 33, 23, 44],
    "City": [
        "Hyderabad", "Chennai", "Bangalore", "Hyderabad",
        "Chennai", "Bangalore", "Hyderabad", "Chennai",
        "Bangalore", "Hyderabad", "Chennai", "Bangalore",
        "Hyderabad", "Chennai", "Bangalore", "Hyderabad",
        "Chennai", "Bangalore", "Hyderabad", "Chennai"
    ],
    "Purchased": [
        1, 0, 1, 1, 0, 0, 1, 0, 0, 1,
        0, 1, 1, 0, 0, 1, 0, 1, 1, 0
    ]
}

df = pd.DataFrame(data)

# Actual Dataset
print(df)

# Separate features and target
X = df[["Age", "City"]]
y = df["Purchased"]

# Split dataset
X_train, X_test, y_train, y_test = train_test_split(
    X, y,
    test_size=0.2,
    random_state=42,
    stratify=y
)

# Preprocessing
preprocessor = ColumnTransformer(
    transformers=[
        ("num", StandardScaler(), ["Age"]),
        ("cat", OneHotEncoder(handle_unknown="ignore"), ["City"])
    ]
)

# Create pipeline
model = Pipeline(
    steps=[
        ("preprocessing", preprocessor),
        ("classifier", LogisticRegression())
    ]
)

# Train pipeline
model.fit(X_train, y_train)

# Make predictions
y_pred = model.predict(X_test)

# Evaluate model
accuracy = accuracy_score(y_test, y_pred)

print("Actual Values:")
print(y_test.values)

print("\nPredicted Values:")
print(y_pred)

print("\nAccuracy:")
print(accuracy)

print("\nAccuracy Percentage:")
print(accuracy * 100)
