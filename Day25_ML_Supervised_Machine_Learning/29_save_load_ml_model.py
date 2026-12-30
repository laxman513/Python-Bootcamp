
import pandas as pd
import joblib

from sklearn.pipeline import Pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LogisticRegression

# Training dataset
data = {
    "Age": [20, 25, 30, 35, 40, 45, 50, 55],
    "Salary": [20000, 25000, 30000, 35000,
               40000, 45000, 50000, 55000],
    "Purchased": [0, 0, 0, 1, 1, 1, 1, 1]
}

df = pd.DataFrame(data)

print(df)

# Separate input and target
X = df[["Age", "Salary"]]
y = df["Purchased"]

# Create ML pipeline
model = Pipeline(
    steps=[
        ("scaler", StandardScaler()),
        ("classifier", LogisticRegression())
    ]
)

# Train model
model.fit(X, y)

print("Model Training Completed")

# Save trained model
joblib.dump(model, "customer_purchase_model.pkl")

print("Model Saved Successfully")

# Load saved model
loaded_model = joblib.load("customer_purchase_model.pkl")

print("Model Loaded Successfully")

# New customer data
new_customer = pd.DataFrame({
    "Age": [32],
    "Salary": [32000]
})

# Predict using loaded model
prediction = loaded_model.predict(new_customer)

probability = loaded_model.predict_proba(new_customer)

print("\nPurchase Probability:")
print(probability)

print("\nNew Customer Prediction:")

if prediction[0] == 1:
    print("Customer Will Purchase")
else:
    print("Customer Will Not Purchase")
