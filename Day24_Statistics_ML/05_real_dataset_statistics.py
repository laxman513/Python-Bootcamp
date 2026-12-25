import pandas as pd
import numpy as np


employees = pd.DataFrame({
    "Name": [
        "Rahul",
        "Priya",
        "Amit",
        "Sneha",
        "Kiran",
        "Anjali",
        "Vikram",
        "Neha"
    ],
    "Salary": [
        50000,
        70000,
        90000,
        120000,
        60000,
        85000,
        150000,
        75000
    ]
})


salary = employees["Salary"]


mean_salary = np.mean(salary)
median_salary = np.median(salary)
std_salary = np.std(salary)

min_salary = np.min(salary)
max_salary = np.max(salary)

q1 = np.percentile(salary, 25)
q3 = np.percentile(salary, 75)

iqr = q3 - q1


print("Employee Data")
print(employees)

print("\nSalary Statistics")
print("-----------------")

print("Mean Salary:", mean_salary)
print("Median Salary:", median_salary)
print("Standard Deviation:", std_salary)
print("Minimum Salary:", min_salary)
print("Maximum Salary:", max_salary)

print("\nQuartiles")
print("---------")

print("Q1:", q1)
print("Q3:", q3)
print("IQR:", iqr)