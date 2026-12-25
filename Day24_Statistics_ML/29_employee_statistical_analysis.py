
import pandas as pd

data = {
    "Name": [
        "Rahul", "Priya", "Amit", "Sneha",
        "John", "Kiran", "David", "Anita"
    ],
    "Age": [25, 28, 29, 32, 29, 29, 35, 30],
    "Department": [
        "IT", "HR", "IT", "Finance",
        "HR", "IT", "IT", "Finance"
    ],
    "Salary": [
        50000, 60000, 55000, 60000,
        65000, 52000, 75000, 68000
    ],
    "Experience": [2, 4, 3, 6, 4, 3, 8, 5]
}

df = pd.DataFrame(data)

print("Statistical Summary:")
print(df[["Age", "Salary", "Experience"]].describe())

print("\nAverage Salary:")
print(df["Salary"].mean())

print("\nMedian Salary:")
print(df["Salary"].median())

print("\nSalary Standard Deviation:")
print(round(df["Salary"].std(), 2))

print("\nAverage Salary By Department:")
print(df.groupby("Department")["Salary"].mean())

# Correlation
print("\nCorrelation:")
print(df[["Experience", "Salary"]].corr())

# IQR outlier detection
q1 = df["Salary"].quantile(0.25)
q3 = df["Salary"].quantile(0.75)

iqr = q3 - q1

lower_bound = q1 - 1.5 * iqr
upper_bound = q3 + 1.5 * iqr

outliers = df[
    (df["Salary"] < lower_bound) |
    (df["Salary"] > upper_bound)
]

print("\nPotential Salary Outliers:")
print(outliers[["Name", "Salary"]])


