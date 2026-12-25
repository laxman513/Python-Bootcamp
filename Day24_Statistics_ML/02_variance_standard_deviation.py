import numpy as np


marks = np.array([60, 65, 70, 75, 80, 85, 90])

mean = np.mean(marks)
variance = np.var(marks)
standard_deviation = np.std(marks)


print("Marks:", marks)
print("Mean:", mean)
print("Variance:", variance)
print("Standard Deviation:", standard_deviation)

print("marks.var():", marks.var())
print("marks.std():", marks.std())