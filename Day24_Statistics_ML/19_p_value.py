import numpy as np
from scipy import stats

marks = np.array([
    72, 75, 78, 80, 74,
    77, 79, 81, 76, 73
])

t_statistic, p_value = stats.ttest_1samp(
    marks,
    popmean=70
)

print("t_statistics:", t_statistic)
print("p_value:", p_value)

print("P-Value:", round(p_value, 4))

if p_value < 0.05:
    print("Result: Statistically Significant")
    print("Decision: Reject the Null Hypothesis")
else:
    print("Result: Not Statistically Significant")
    print("Decision: Fail to Reject the Null Hypothesis")