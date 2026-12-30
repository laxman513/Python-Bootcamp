
# Program 21: Median and Mode Imputation

## Objective
Learn how to fill missing values using median and mode.

## 1. Median

Median is the middle value after sorting the data.

Example:
10, 20, 30, 40, 100

Median = 30

Median is useful when data contains unusually high or low values (outliers).

## 2. Mode

Mode is the most frequently occurring value.

Example:
Hyderabad, Chennai, Hyderabad

Mode = Hyderabad

Mode is useful for filling missing categorical values.

## 3. Important Functions

- median() - calculates the median.
- mode() - calculates the most frequent value.
- fillna() - replaces missing values.
- mode()[0] - selects the first mode if multiple modes exist.

## Expected Result

Missing Age should become 21.5.
Missing City should become Hyderabad.

There should be zero missing values after imputation.
