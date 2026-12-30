import pandas as pd
from sklearn.preprocessing import OrdinalEncoder

data = {
    "Satisfaction": [
        "High",
        "Low",
        "Medium",
        "High",
        "Low"
    ]
}

df = pd.DataFrame(data)

print("Original Dataset:")
print(df)

# Create OrdinalEncoder
encoder = OrdinalEncoder(
    categories=[["Low","Medium","High"]]    
)

# Convert categories into numbers
df["Satisfaction_Encoded"] = encoder.fit_transform(df[["Satisfaction"]])

print("\nDataset After Ordinal Encoding:")
print(df)

print("\nEncoding Order:")
print(encoder.categories_)