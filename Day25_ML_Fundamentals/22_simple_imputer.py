import pandas as pd
import numpy as np
from sklearn.impute import SimpleImputer

data = {
    "Age": [20,21,np.nan,22,23],
    "Marks": [85,np.nan,90,75,80]
}

df = pd.DataFrame(data)

print("Original Dataset:")
print(df)

# Create an imputer using mean strategy
imputer = SimpleImputer(strategy="mean")

# Calculate mean and fill missing values
imputed_data = imputer.fit_transform(df)

# Convert the result back to DataFrame
df_imputed = pd.DataFrame(
    imputed_data,
    columns=df.columns
)

print("\nDataset After Imputation:")
print(df_imputed)

print("\nMissing Values:")
print(df_imputed.isnull().sum())