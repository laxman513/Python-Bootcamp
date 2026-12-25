
# Program 28 – Employee Dataset Creation and Cleaning

## Objective

Create an employee dataset and clean missing values.

## Concepts covered

- Pandas DataFrame
- Missing values
- isnull()
- fillna()
- mean()
- median()
- Data cleaning

## Project scenario

We have employee information containing:

- Employee name
- Age
- Department
- Salary
- Experience

Some employee records contain missing values.

Our task is to identify and handle them.

## Why is data cleaning important?

Real-world datasets are not always complete.

Missing or incorrect data can affect
statistical analysis and Machine Learning.

## Expected learning

Create a dataset, inspect missing values,
and produce a cleaned dataset.

## Explanation
We create an employee dataset containing eight employees.

Some values are missing:
- Age is missing for two employees.
- Salary is missing for one employee.
- Experience is missing for one employee.
- Department is missing for one employee.
We handle them as follows:
Column	Method
Age	Median
Salary	Median
Experience	Median
Department	Mode
Why median for numerical values? It is less affected by extreme values than the mean.

Why mode for Department? It fills the missing category using the most frequent department.