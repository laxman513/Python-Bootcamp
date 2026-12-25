import numpy as np

marks = np.array([50,60,70,80,90])

mean = np.mean(marks)

std = np.std(marks)

standardized = (marks - mean) / std

print("Original Marks:", marks)
print("Original Mean:", mean)
print("Original Standard Deviation:", round(std, 2))

print("Standardized Values:", np.round(standardized, 2))
print("New Mean:", round(np.mean(standardized), 2))
print("New Standard Deviation:", round(np.std(standardized), 2))