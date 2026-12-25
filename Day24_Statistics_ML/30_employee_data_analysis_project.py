import pandas as pd
from sklearn.preprocessing import MinMaxScaler

# Step 1: Create dataset
data = {
    "Name": [
        "Rahul", "Priya", "Amit", "Sneha",
        "Jhon", "Kiran", "David", "Anita"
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

print("STEP 1: Original Dataset")
print(df)

# Step 2: Check missing values
print("\nSTEP 2: Missing Values")
print(df.isnull().sum())

# Step 3: Handle missing values
df["Age"] = df["Age"].fillna(df["Age"].median())
df["Salary"] = df["Salary"].fillna(df["Salary"].median())
df["Experience"] = df["Experience"].fillna(df["Experience"].median())

df["Department"] = df["Department"].fillna(df["Department"].mode()[0])

print("\nSTEP 3: Cleaned Dataset")
print(df)

# Step 4: Statistical analysis
print("\nSTEP 4: Statistical Summary")
print(df[["Age", "Salary", "Experience"]].describe())

# Step 5: Detect salary outliers
q1 = df["Salary"].quantile(0.25)
q3 = df["Salary"].quantile(0.75)
iqr = q3 - q1

lower_boud = q1 - 1.5 * iqr
upper_boud = q3 + 1.5 * iqr

outliers = df[
    (df["Salary"] < lower_boud) | 
    (df["Salary"] > upper_boud)
]

print("\nSTEP 5: Potential Salary Outliers")
print(outliers[["Name", "Salary"]])

# Step 6: Feature scaling
scaler = MinMaxScaler()

df[["Age", "Salary", "Experience"]] = scaler.fit_transform(
    df[["Age", "Salary", "Experience"]]
)

print("\nSTEP 6: Scaled Numerical Features")
print(df[["Age", "Salary", "Experience"]].round(2))

# Step 7: Categorical encoding
encoded_df = pd.get_dummies(
    df,
    columns=["Department"],
    dtype=int
)

print("\nSTEP 7: Encoded Dataset")
print(encoded_df)

# Step 8: Final dataset information
print("\nSTEP 8: Final Dataset Shape")
print(encoded_df.shape)

print("\nRemaining Missing Values")
print(encoded_df.isnull().sum().sum())

print("\nDay 24 Final Project Completed!")

