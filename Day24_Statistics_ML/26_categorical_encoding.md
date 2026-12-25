## Explanation
Our original dataset contains department names:
- IT
- HR
- Finance
The pd.get_dummies() function creates a separate column for each department.

For example:
- Department_IT
- Department_HR
- Department_Finance
If an employee belongs to IT, the IT column gets 1 and the other department columns get 0.


# Program 26 – Categorical Data Encoding

## Objective
Understand how to convert text categories
into numerical values.

## What is Categorical Data?

Categorical data represents groups or labels.

Example:

Gender:
Male, Female

Department:
HR, IT, Finance

Machine Learning algorithms generally
require numerical input.

Encoding converts categories into numbers.

## Types of Encoding

### 1. Label Encoding

Assigns a numerical value to each category.

Example:
Red = 0
Green = 1
Blue = 2

### 2. One-Hot Encoding

Creates separate columns for categories.

Example:

Department

IT
HR
Finance

Becomes:

Department_IT
Department_HR
Department_Finance

## Important Pandas function

pd.get_dummies()

## Important note

Label encoding can accidentally imply an
order between categories.

For nominal categories such as department,
one-hot encoding is often more appropriate.
