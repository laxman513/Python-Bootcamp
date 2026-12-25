import numpy as np
from scipy import stats

np.random.seed(42)

marks = np.random.normal(
    loc=70,
    scale=10,
    size=100
)

sample_mean = np.mean(marks)

standard_error = stats.sem(marks)

confidence_interval = stats.t.interval(
    confidence=0.95,
    df=len(marks) - 1,
    loc=sample_mean,
    scale=standard_error
)

print("Standard error:", standard_error)

print("Sample Mean:", round(sample_mean, 2))

print(
    "95% Confidence Interval:",
    np.round(confidence_interval, 2)
)