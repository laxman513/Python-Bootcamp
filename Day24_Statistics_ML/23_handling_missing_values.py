import pandas as pd

data = {
    "Name": ["Rahul", "Priya", "Amit", "Sneha", "John"],
    "Age": [25, None, 30, 28, None],
    "Salary": [50000, 60000, None, 55000, 65000]
}

df = pd.DataFrame(data)

print("Original Dataset:")
print(df)

# Replace missing Age with mean:
df["Age"] = df["Age"].fillna(df["Age"].mean())

# Replace missing Salary with median:
df["Salary"] = df["Salary"].fillna(df["Salary"].median())

print("\nDataset After Handling Missing Values:")
print(df)

print("\nRemaining Missing Values:")
print(df.isnull().sum())