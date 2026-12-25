
# Program 27 – Exploratory Data Analysis (EDA)

## Objective
Learn how to explore and understand a dataset
before applying Machine Learning.

## What is EDA?

EDA means Exploratory Data Analysis.

It is the process of examining a dataset
to understand its structure, quality,
patterns and relationships.

## Important Pandas functions

- head() - Displays first five rows.
- tail() - Displays last five rows.
- shape - Displays rows and columns.
- info() - Displays column information.
- describe() - Displays statistical summary.
- isnull().sum() - Counts missing values.
- value_counts() - Counts category occurrences.
- groupby() - Groups data for analysis.

## Why is EDA important?

Before building an ML model, we should
understand:

1. How many records are available?
2. Which columns exist?
3. Are there missing values?
4. What are the average values?
5. Are there unusual values?
6. Are there patterns between columns?

## Important note

EDA helps us understand the dataset.
It does not automatically prove relationships
or causation.


## Explanation
EDA is one of the most important steps before machine learning.

Let's understand the functions:
- head() – Shows the first five records.
- shape – Shows the number of rows and columns.
- info() – Shows data types and non-null counts.
- describe() – Shows statistical information such as mean, minimum and maximum.
- value_counts() – Counts employees in each department.
- groupby() – Calculates average salary department-wise.