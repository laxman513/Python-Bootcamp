# Program 07 – Exploring the Iris Dataset

## Objective
Understand a dataset and convert it into a Pandas DataFrame.

## Concepts

1. Dataset
2. Features
3. Target
4. Pandas
5. DataFrame
6. head()
7. shape
8. columns

## Explanation

load_iris() loads the Iris dataset.

iris.data contains flower measurements.

iris.target contains flower species numbers.

pd.DataFrame() converts the measurements into a table.

df["species"] adds the target column.

df.head() displays the first five records.

df.shape displays rows and columns.

df.columns displays column names.

## Real-world example

In banking, Pandas can display customer transaction
records in a tabular format for analysis.

## Expected output

Dataset shape: (150, 5)

Five columns:
- sepal length (cm)
- sepal width (cm)
- petal length (cm)
- petal width (cm)
- species

## Run command

python .\07_explore_iris_dataset.py

## Interview questions

Q1. What is Pandas?

Pandas is a Python library used for data manipulation
and analysis.

Q2. What is a DataFrame?

A two-dimensional data structure containing rows
and columns.

Q3. What does head() do?

It displays the first five rows by default.

Q4. What does shape return?

It returns the number of rows and columns.

Q5. What is the difference between a feature and target?

Features are inputs; target is the value to predict.