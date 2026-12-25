import numpy as np

values = np.array([10, 20, 30, 40, 50])

minimum = np.min(values)

maximum = np.max(values)

normalized = (values - minimum) / (maximum - minimum)

print("Original Values:", values)
print("Minimum:", minimum)
print("Maximum:", maximum)
print("Normalized Values:", normalized)

print(values - minimum)
print(maximum - minimum)