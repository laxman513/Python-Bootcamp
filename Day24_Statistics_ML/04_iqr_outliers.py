import numpy as np


salaries = np.array([
    40000,
    45000,
    50000,
    55000,
    60000,
    65000,
    70000,
    80000,
    100000,
    300000
])


q1 = np.percentile(salaries, 25)
q3 = np.percentile(salaries, 75)

iqr = q3 - q1

lower_bound = q1 - (1.5 * iqr)
upper_bound = q3 + (1.5 * iqr)

outliers = salaries[
    (salaries < lower_bound) |
    (salaries > upper_bound)
]


print("Salaries:", salaries)

print("Q1:", q1)
print("Q3:", q3)
print("IQR:", iqr)

print("Lower Bound:", lower_bound)
print("Upper Bound:", upper_bound)

print("Outliers:", outliers)