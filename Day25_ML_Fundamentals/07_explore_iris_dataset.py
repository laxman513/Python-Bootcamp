from sklearn.datasets import load_iris
import pandas as pd

# Load dataset
iris = load_iris()

# Convert measurements into DataFrame
df = pd.DataFrame(
    iris.data,
    columns=iris.feature_names
)

# Add flower species
df["species"] = iris.target

# Display first five records
print("First five records:")
print(df.head())

# Display dataset dimensions
print("\nDataset shape:")
print(df.shape)

# Display column names
print("\nColumn names:")
print(df.columns)