
import pandas as pd
import joblib

from sklearn.model_selection import train_test_split
from sklearn.compose import ColumnTransformer
from sklearn.preprocessing import StandardScaler, OneHotEncoder
from sklearn.pipeline import Pipeline
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score, confusion_matrix, classification_report

# Step 1: Create dataset
data = {
    "Age": [20, 25, 30, 35, 40, 45, 50, 55,
            22, 27, 32, 37, 42, 47, 52, 57,
            24, 29, 34, 39, 44, 49, 54, 59],

    "Salary": [20000, 25000, 30000, 35000,
               40000, 45000, 50000, 55000,
               22000, 27000, 32000, 37000,
               42000, 47000, 52000, 57000,
               24000, 29000, 34000, 39000,
               44000, 49000, 54000, 59000],

    "City": [
        "Hyderabad", "Chennai", "Bangalore", "Hyderabad",
        "Chennai", "Bangalore", "Hyderabad", "Chennai",
        "Bangalore", "Hyderabad", "Chennai", "Bangalore",
        "Hyderabad", "Chennai", "Bangalore", "Hyderabad",
        "Chennai", "Bangalore", "Hyderabad", "Chennai",
        "Bangalore", "Hyderabad", "Chennai", "Bangalore"
    ],

    "Purchased": [
        0, 0, 0, 1, 1, 1, 1, 1,
        0, 0, 0, 1, 1, 1, 1, 1,
        0, 0, 1, 1, 1, 1, 1, 1
    ]
}

df = pd.DataFrame(data)

print("Dataset:")
print(df.head())

# Step 2: Separate inputs and target
X = df[["Age", "Salary", "City"]]
y = df["Purchased"]

# Step 3: Split dataset
X_train, X_test, y_train, y_test = train_test_split(
    X, y,
    test_size=0.25,
    random_state=42,
    stratify=y
)

# Step 4: Preprocessing
preprocessor = ColumnTransformer(
    transformers=[
        ("num", StandardScaler(), ["Age", "Salary"]),
        ("cat", OneHotEncoder(handle_unknown="ignore"), ["City"])
    ]
)

# Step 5: Create pipeline
model = Pipeline(
    steps=[
        ("preprocessing", preprocessor),
        ("classifier", LogisticRegression())
    ]
)

# Step 6: Train model
model.fit(X_train, y_train)

print("\nModel Training Completed")

# Step 7: Make test predictions
y_pred = model.predict(X_test)

# Step 8: Evaluate model
accuracy = accuracy_score(y_test, y_pred)

print("\nActual Values:")
print(y_test.values)

print("\nPredicted Values:")
print(y_pred)

print("\nAccuracy:")
print(accuracy)

print("\nAccuracy Percentage:")
print(accuracy * 100)

print("\nConfusion Matrix:")
print(confusion_matrix(y_test, y_pred))

print("\nClassification Report:")
print(classification_report(y_test, y_pred, zero_division=0))

# Step 9: Save trained model
joblib.dump(model, "final_customer_model.pkl")

print("\nModel Saved Successfully")

# Step 10: Load model
loaded_model = joblib.load("final_customer_model.pkl")

print("Model Loaded Successfully")

# Step 11: Predict for a new customer
new_customer = pd.DataFrame({
    "Age": [50],
    "Salary": [50000],
    "City": ["Hyderabad"]
})

new_prediction = loaded_model.predict(new_customer)
new_probability = loaded_model.predict_proba(new_customer)

print("\nNew Customer:")
print(new_customer)

print("\nNew Customer Prediction:")
print(new_prediction)

print("\nPurchase Probability:")
print(new_probability)

if new_prediction[0] == 1:
    print("Customer Will Purchase")
else:
    print("Customer Will Not Purchase")
