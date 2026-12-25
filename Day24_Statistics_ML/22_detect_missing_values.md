
# Program 22 – Detecting Missing Values

## Objective
Learn how to identify missing values in a dataset using Pandas.

## What are missing values?

Missing values are data entries that are not available.

Example:

| Name | Age | Salary |
|---|---:|---:|
| Rahul | 25 | 50000 |
| Priya | NaN | 60000 |
| Amit | 30 | NaN |

NaN means Not a Number and is commonly used
to represent missing numerical data.

## Important Pandas functions

- isnull() - Identifies missing values.
- isnull().sum() - Counts missing values per column.
- isnull().sum().sum() - Counts all missing values.
- notnull() - Identifies available values.

## Why is this important?

Machine Learning models generally need clean data.
Missing values must be identified before training.

## Expected learning

We should be able to identify which columns
contain missing values and how many are missing.

Explanation
- pd.DataFrame() creates a table from our data.
- None represents a missing value.
- isnull() identifies missing entries.
- sum() counts missing values in each column.
- notnull() identifies entries that are available.
Real-world example: In a banking dataset, some customers may not have provided their age or salary. Before using that dataset for ML, we need to identify those missing entries.
