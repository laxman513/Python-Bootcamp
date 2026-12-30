
# Program 20: Handling Missing Values

## Objective
Learn how to identify and handle missing values in a dataset.

## Concept
Real-world datasets often contain missing information.

Missing Value Imputation means replacing missing values with suitable values.

## Common approaches

1. Mean: Average of available values.
2. Median: Middle value after sorting.
3. Mode: Most frequently occurring value.
4. Removing rows: Delete records containing missing values.

## Important functions

- np.nan: Represents a missing numerical value.
- isnull(): Identifies missing values.
- sum(): Counts missing values.
- mean(): Calculates average.
- fillna(): Replaces missing values.

## Real-world example
A student database may have missing marks or ages.
We can fill missing values using suitable statistical methods.

## Interview questions

1. What is a missing value?
   A value that is absent from a dataset.

2. What is imputation?
   Replacing missing values with suitable values.

3. What does fillna() do?
   Replaces missing values.

4. What is the difference between mean and median?
   Mean is the average; median is the middle value after sorting.

5. Why handle missing values?
   Many ML algorithms cannot directly process missing numerical values.
