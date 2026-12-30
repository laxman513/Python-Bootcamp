
import pandas as pd

data = {
    "City": [
        "Hyderabad",
        "Chennai",
        "Bangalore",
        "Hyderabad",
        "Chennai"
    ]
}

df = pd.DataFrame(data)

print("Original Dataset:")
print(df)

# Perform One-Hot Encoding
encoded_df = pd.get_dummies(df, columns=["City"], dtype=int)

print("\nDataset After One-Hot Encoding:")
print(encoded_df)

