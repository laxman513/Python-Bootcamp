
# Program 25 – Feature Scaling

## Explanation
Imagine comparing two employee features:
- Age: 25
- Salary: ₹80,000
Their numerical ranges are very different.

Feature scaling puts numerical features on comparable scales.

We learn two techniques:
1. Min-Max Scaling converts values between 0 and 1.
2. Standardization transforms values based on their mean and standard deviation.
For this example, the original salary values range from 20,000 to 100,000.

## Objective
Understand why feature scaling is required
in Machine Learning.

## What is Feature Scaling?

Feature scaling means converting numerical
features into a comparable range.

Example:

Age: 20 to 60
Salary: 20000 to 150000

Salary has much larger numerical values.

Some Machine Learning algorithms can be
affected by these differences in scale.

## Min-Max Scaling

Formula:

X_scaled = (X - X_min) / (X_max - X_min)

It normally converts values into a range
between 0 and 1.

## Standardization

Formula:

Z = (X - Mean) / Standard Deviation

It transforms data to have mean 0
and standard deviation 1.

## Important NumPy functions

- np.min()
- np.max()
- np.mean()
- np.std()

## Important note

Scaling is particularly useful for algorithms
such as KNN, K-Means and gradient-based models.

Tree-based models generally do not require
feature scaling.
