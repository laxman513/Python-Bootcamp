import numpy as np

np.random.seed(42)

population = np.random.exponential(
    scale=10,
    size=10000
)

sample_means = []

for i in range(1000):

    sample = np.random.choice(
        population,
        size=30,
        replace=True
    )

    sample_means.append(np.mean(sample))

sample_means = np.array(sample_means)

print("Sample Means:", sample_means)

print("Population Mean:", round(np.mean(population), 2))

print("Mean of Sample Means:", round(np.mean(sample_means), 2))

print(
    "Standard Deviation of Sample Means:",
    round(np.std(sample_means), 2)
)