import numpy as np

marks = np.array([50,60,70,80,90])

mean = np.mean(marks)
std = np.std(marks)

z_score = (marks - mean) / std

print("Marks", marks)
print("Mean", mean)
print("Standard Deviation", round(std, 2))
print("Z-Score", np.round(z_score, 2))