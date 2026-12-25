# Program 01 — Mean, Median & Mode

## Objective

Learn three fundamental statistical measures:

- Mean
- Median
- Mode

These measures are commonly used in Machine Learning and Exploratory Data Analysis.

## Concepts

### Mean

Mean is the arithmetic average.

Formula:

Mean = Sum of all values / Number of values

Example:

10, 20, 30

Mean = (10 + 20 + 30) / 3
     = 20

### Median

Median is the middle value after sorting the data.

Example:

10, 20, 30

Median = 20

For an even number of values:

10, 20, 30, 40

Median = (20 + 30) / 2
       = 25

### Mode

Mode is the value that occurs most frequently.

Example:

10, 20, 20, 30, 40

Mode = 20

## Steps

1. Create a dataset.
2. Calculate the mean using NumPy.
3. Calculate the median using NumPy.
4. Calculate the mode using Pandas.
5. Print the results.

## Expected Output

The program should display:

- Dataset
- Mean
- Median
- Mode

## Key Point

Mean can be strongly affected by extreme values.

Median is generally more resistant to outliers.

Mode is useful when identifying the most frequently occurring value.