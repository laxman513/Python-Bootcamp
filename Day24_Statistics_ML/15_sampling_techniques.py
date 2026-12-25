import numpy as np

np.random.seed(42)

population = np.arange(1,101)

random_sample = np.random.choice(
    population,
    size=10,
    replace=False
)

print("Population Size:", len(population))

print("Sample Size:", len(random_sample))

print("Selected Employees:", random_sample)

print("Population Mean:", np.mean(population))

print("Sample Mean:", round(np.mean(random_sample), 2))