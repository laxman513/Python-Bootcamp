
import pandas as pd

from sklearn.compose import ColumnTransformer
from sklearn.preprocessing import OneHotEncoder, StandardScaler

data = {
    "Age": [25, 30, 35, 28, 40],
    "City": [
        "Hyderabad",
        "Chennai",
        "Bangalore",
        "Hyderabad",
        "Chennai"
    ],
    "Salary": [30000, 45000, 60000, 40000, 70000]
}

df = pd.DataFrame(data)

print("Original Dataset:")
print(df)

# Create ColumnTransformer
preprocessor = ColumnTransformer(
    transformers=[
        ("num", StandardScaler(), ["Age", "Salary"]),
        ("cat", OneHotEncoder(), ["City"])
    ]
)

# Apply preprocessing
processed_data = preprocessor.fit_transform(df)

print("\nProcessed Dataset:")
print(processed_data)

print("\nProcessed Dataset Shape:")
print(processed_data.shape)