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
    150000
])

q1 = np.percentile(salaries, 25)
q2 = np.percentile(salaries, 50)
q3 = np.percentile(salaries, 75)

print("Salaries:", salaries)

print("Q1 (25th percentile):", q1)
print("Q2 (50th percentile):", q2)
print("Q3 (75th percentile):", q3)