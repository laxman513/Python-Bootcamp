
import pandas as pd
import numpy as np

# Create sample dataset
data = {
    "Age": [20, 21, np.nan, 22, 23],
    "Marks": [85, np.nan, 90, 75, 80]
}

df = pd.DataFrame(data)

print("Original Dataset:")
print(df)

# Check missing values
print("\nMissing Values:")
print(df.isnull().sum())

# Fill missing values using mean
df["Age"] = df["Age"].fillna(df["Age"].mean())

df["Marks"] = df["Marks"].fillna(df["Marks"].mean())

print("\nDataset After Filling Missing Values:")
print(df)

# Check missing values again
print("\nMissing Values After Filling:")
print(df.isnull().sum())
