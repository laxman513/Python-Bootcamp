
import pandas as pd

data = {
    "Name": ["Rahul", "Priya", "Amit", "Sneha"],
    "Department": ["IT", "HR", "Finance", "IT"]
}

df = pd.DataFrame(data)

print("Original Dataset:")
print(df)

# One-Hot Encoding
encoded_df = pd.get_dummies(
    df,
    columns=["Department"],
    dtype=int
)

print("\nDataset After One-Hot Encoding:")
print(encoded_df)
