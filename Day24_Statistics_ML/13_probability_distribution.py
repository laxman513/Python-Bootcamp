import numpy as np

outcomes = np.array([1,2,3,4,5,6])

probabilities = np.array([1/6,1/6,1/6,1/6,1/6,1/6])

print("Possible Outcomes:", outcomes)

print("Probabilities:", np.round(probabilities, 3))

print("Total Probability:", probabilities.sum())

expected_value = np.sum(outcomes * probabilities)

print("Expected Value:", round(expected_value, 2))
