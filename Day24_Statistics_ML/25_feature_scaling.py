
import numpy as np

salary = np.array([20000, 40000, 60000, 80000, 100000])

# Min-Max Scaling
minimum = np.min(salary)
maximum = np.max(salary)

min_max_scaled = (
    (salary - minimum) / (maximum - minimum)
)

# Standardization
mean = np.mean(salary)
std = np.std(salary)

standardized = (salary - mean) / std

print("Original Salary:")
print(salary)

print("\nMin-Max Scaled:")
print(np.round(min_max_scaled, 2))

print("\nStandardized Values:")
print(np.round(standardized, 2))

print("\nScaled Mean:", round(np.mean(standardized), 2))
