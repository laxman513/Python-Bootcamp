import numpy as np
from scipy import stats

group_a = np.array([
    70, 72, 75, 78, 80
])

group_b = np.array([
    82, 84, 85, 87, 87
])

t_statistic, p_value = stats.ttest_ind(
    group_a,
    group_b,
    equal_var=False
)

print("Group A Mean:", np.mean(group_a))

print("Group B Mean:", np.mean(group_b))

print("T-Statistic:", round(t_statistic, 2))

print("P-Value bfore round:", p_value)

print("P-Value:", round(p_value, 4))

if p_value < 0.05:
    print("Decision: Reject the Null Hypothesis")
else:
    print("Decision: Fail to Reject the Null Hypothesis")
    