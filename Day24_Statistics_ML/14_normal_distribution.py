import numpy as np

np.random.seed(42)

marks = np.random.normal(
    loc=70,
    scale=10,
    size=1000
)

print("First 10 Marks:", np.round(marks[:10], 2))

print("Mean:", round(np.mean(marks), 2))

print("Standard Deviation:", round(np.std(marks), 2))

print("Minimum:", round(np.min(marks), 2))

print("Maximum:", round(np.max(marks), 2))