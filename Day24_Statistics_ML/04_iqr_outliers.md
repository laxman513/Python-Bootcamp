# Program 04 — IQR & Outlier Detection

## Objective

Learn:

- Interquartile Range (IQR)
- Lower bound
- Upper bound
- Outlier detection

## IQR

IQR means Interquartile Range.

Formula:

IQR = Q3 - Q1

The IQR represents the spread of the middle 50% of the data.

## Outlier Detection

A common rule is:

Lower Bound = Q1 - 1.5 × IQR

Upper Bound = Q3 + 1.5 × IQR

Values outside these bounds are considered potential outliers.

## Steps

1. Create a dataset.
2. Calculate Q1.
3. Calculate Q3.
4. Calculate IQR.
5. Calculate lower and upper bounds.
6. identify outliers.

## Why This Matters in ML

Outliers can affect:

- Mean
- Variance
- Linear Regression
- Distance-based algorithms
- Data visualization

Therefore, detecting outliers is an important part of data preprocessing.