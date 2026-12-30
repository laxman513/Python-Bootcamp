
from sklearn.datasets import load_iris
from sklearn.preprocessing import StandardScaler, MinMaxScaler
import pandas as pd

# Load dataset
iris = load_iris()

X = iris.data

# Original data
print("Original Data:")
print(X[:5])

# Standard Scaling
standard_scaler = StandardScaler()
X_standard = standard_scaler.fit_transform(X)

print("\nStandard Scaled Data:")
print(X_standard[:5])

# Min-Max Scaling
minmax_scaler = MinMaxScaler()
X_minmax = minmax_scaler.fit_transform(X)

print("\nMin-Max Scaled Data:")
print(X_minmax[:5])

# Compare feature ranges
df = pd.DataFrame({
    "Original": X[0],
    "Standard Scaled": X_standard[0],
    "MinMax Scaled": X_minmax[0]
}, index=iris.feature_names)

print("\nComparison of First Flower:")
print(df)
