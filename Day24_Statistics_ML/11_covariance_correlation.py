import numpy as np

experience = np.array([1, 2, 3, 4, 5, 6])

salary = np.array([30000, 35000, 40000, 50000, 55000, 65000])

covariance = np.cov(experience, salary)

correlation = np.corrcoef(experience, salary)

print("Experience:", experience)
print("Salary:", salary)

print("\nCovariance of Matrix:")
print(covariance)

print("\nCorrelation of Matrix:")
print(correlation)

print("\nCorrelation Value:", round(correlation[0, 1], 2))