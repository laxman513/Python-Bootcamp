
# Program 22: SimpleImputer

## Objective
Learn to handle missing values using Scikit-learn SimpleImputer.

## Important Concepts

### 1. SimpleImputer
Scikit-learn tool used to fill missing values.

### 2. strategy="mean"
Fills missing numerical values using the column mean.

Other strategies:
- mean: Average value
- median: Middle value
- most_frequent: Most common value
- constant: A fixed value

### 3. fit_transform()

fit():
Learns the required statistics, such as column means.

transform():
Uses those statistics to replace missing values.

fit_transform():
Performs both operations.

### 4. Expected Result

Age missing value = 21.5
Marks missing value = 82.5

There should be zero missing values.
