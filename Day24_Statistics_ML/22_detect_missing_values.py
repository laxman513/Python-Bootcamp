import pandas as pd

data = {
    "Name": ["Rahul", "Priya", "Amit", "Sneha", "John"],
    "Age": [25, None, 30, 28, None],
    "Salary": [50000, 60000, None, 55000, 65000]
}

df = pd.DataFrame(data)

print("Original Dataset:")
print(df)

print("\nMissing Values:")
print(df.isnull())

print("\nMissing Values per Column:")
print(df.isnull().sum())

print("\nTotal Missing Values:")
print(df.isnull().sum().sum())

print("\nAvailable Values:")
print(df.notnull())