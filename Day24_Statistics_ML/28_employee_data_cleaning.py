
import pandas as pd

# Create employee dataset
data = {
    "Name": [
        "Rahul", "Priya", "Amit",
        "Sneha", "John", "Kiran",
        "David", "Anita"
    ],
    "Age": [
        25, 28, None, 32,
        29, None, 35, 30
    ],
    "Department": [
        "IT", "HR", "IT", "Finance",
        "HR", "IT", None, "Finance"
    ],
    "Salary": [
        50000, 60000, 55000, None,
        65000, 52000, 75000, 68000
    ],
    "Experience": [
        2, 4, 3, 6, None, 3, 8, 5
    ]
}

df = pd.DataFrame(data)

print("Original Dataset:")
print(df)

print("\nMissing Values:")
print(df.isnull().sum())

# Fill numerical missing values
df["Age"] = df["Age"].fillna(df["Age"].median())

df["Salary"] = df["Salary"].fillna(df["Salary"].median())

df["Experience"] = df["Experience"].fillna(
    df["Experience"].median()
)

# Fill categorical missing value
df["Department"] = df["Department"].fillna(
    df["Department"].mode()[0]
)

print("\nCleaned Dataset:")
print(df)

print("\nRemaining Missing Values:")
print(df.isnull().sum())
