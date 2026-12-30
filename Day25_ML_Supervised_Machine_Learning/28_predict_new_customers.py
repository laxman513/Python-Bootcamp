
import pandas as pd

from sklearn.compose import ColumnTransformer
from sklearn.preprocessing import OneHotEncoder, StandardScaler
from sklearn.pipeline import Pipeline
from sklearn.linear_model import LogisticRegression

# Training dataset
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

# Separate input and target
X = df[["Age", "City"]]
y = df["Purchased"]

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

# Train the model
model.fit(X, y)

# New customers
new_customers = pd.DataFrame({
    "Age": [26, 35, 45],
    "City": ["Hyderabad", "Chennai", "Mumbai"]
})

# Predict purchase
predictions = model.predict(new_customers)

# Predict probabilities
probabilities = model.predict_proba(new_customers)

print("New Customers:")
print(new_customers)

print("\nPurchase Predictions:")
print(predictions)

print("\nPurchase Probabilities:")
print(probabilities)

print("\nPrediction Results:")

for i in range(len(new_customers)):

    if predictions[i] == 1:
        result = "Will Purchase"
    else:
        result = "Will Not Purchase"

    print(
        f"Customer {i + 1}: {result} "
        f"(Probability: {probabilities[i][1] * 100:.2f}%)"
    )
