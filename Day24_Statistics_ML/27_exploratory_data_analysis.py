import pandas as pd

data = {
    "Name": ["Rahul", "Priya", "Amit", "Sneha", "John"],
    "Age": [25, 28, 30, 27, 35],
    "Department": ["IT", "HR", "IT", "Finance", "HR"],
    "Salary": [50000, 60000, 55000, 65000, 70000]
}

df = pd.DataFrame(data)

print("First Five Records:")
print(df.head())

print("\nDataset Shape:")
print(df.shape)

print("\nDataset Information:")
df.info()

print("\nStatistical Summary:")
print(df.describe())

print("\nDepartment Count:")
print(df["Department"].value_counts())

print("\nAverage Salary By Department:")
print(df.groupby("Department")["Salary"].mean())