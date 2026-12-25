
# Program 24 – Detecting Outliers Using IQR

## Objective
Learn how to identify outliers using IQR.

## What is an Outlier?

An outlier is a value that is unusually
different from the other values.

Example:

10, 12, 15, 18, 20, 150

Here, 150 is much larger than the other values.

## What is IQR?

IQR means Interquartile Range.

IQR = Q3 - Q1

- Q1 = 25th percentile
- Q3 = 75th percentile

## Outlier boundaries

Lower Bound = Q1 - (1.5 * IQR)

Upper Bound = Q3 + (1.5 * IQR)

Values outside these boundaries are
potential outliers.

## Important NumPy functions

- np.percentile()
- np.where()

## Why is this important?

Outliers can affect statistical calculations
and some Machine Learning algorithms.

Do not automatically remove every outlier.
First investigate whether it is an error
or a genuine observation.


Explanation
Suppose we have employee salaries or product prices.

Most values may fall within a normal range, but one value may be unusually high.

IQR helps identify such unusual values.
- np.percentile() calculates Q1 and Q3.
- iqr calculates the difference between Q3 and Q1.
- The lower and upper bounds define the expected range.
- Values outside this range are flagged as potential outliers.
