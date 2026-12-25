import numpy as np
from scipy.stats import chi2_contingency

# Rows represent departments.
# Columns represent satisfaction levels.

data = np.array([
    [40, 10],
    [30, 20],
    [20, 30]
])

chi_square, p_value, degrees_of_freedom, expected = (
    chi2_contingency(data)
)

print("Observed Data:")
print(data)

print("\nChi-Square Statistic:", round(chi_square, 2))

print("P-Value:", round(p_value, 4))

print("Degrees of Freedom:", degrees_of_freedom)

print("\nExpected Frequencies:")
print(np.round(expected, 2))

if p_value < 0.05:
    print("\nDecision: Reject the Null Hypothesis")
else:
    print("\nDecision: Fail to Reject the Null Hypothesis")