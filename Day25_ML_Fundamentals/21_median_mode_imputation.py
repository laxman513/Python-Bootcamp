
import pandas as pd
import numpy as np

data = {
    "Age": [20, 21, np.nan, 22, 100],
    "City": ["Hyderabad", "Chennai", "Hyderabad", np.nan, "Hyderabad"]
}

df = pd.DataFrame(data)

print("Original Dataset:")
print(df)

# Fill missing Age using Median
df["Age"] = df["Age"].fillna(df["Age"].median())

# Fill missing City using Mode
df["City"] = df["City"].fillna(df["City"].mode()[0])

print("\nDataset After Imputation:")
print(df)

print("\nMissing Values:")
print(df.isnull().sum())
