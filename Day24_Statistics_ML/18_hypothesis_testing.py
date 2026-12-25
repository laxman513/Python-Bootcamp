import numpy as np
from scipy import stats

marks = np.array([
    72, 75, 78, 80, 74,
    77, 79, 81, 76, 73
])

claimed_mean = 70

t_statistic, p_value = stats.ttest_1samp(
    marks,
    popmean=claimed_mean
)

print("Sample Mean:", np.mean(marks))

print("T-Statistic:", round(t_statistic, 2))

print("P-Value:", round(p_value, 4))

if p_value < 0.05:
    print("Decision: Reject the Null Hypothesis")
else:
    print("Decision: Fail to Reject the Null Hypothesis")