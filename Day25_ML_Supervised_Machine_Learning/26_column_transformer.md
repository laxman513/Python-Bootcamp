
# Program 26: ColumnTransformer

## Objective
Apply different preprocessing methods to different columns.

## Important Concepts

### ColumnTransformer
Allows different transformations on different columns.

### Numerical columns
Age and Salary:
Processed using StandardScaler.

### Categorical columns
City:
Processed using OneHotEncoder.

### transformers
Contains three items for each transformation:
1. Transformation name
2. Transformer object
3. Columns to process

### fit_transform()
Learns the required preprocessing values and transforms the dataset.

## Expected Result
- Age and Salary are scaled.
- City is converted into separate numerical columns.
- Original 3 columns become 5 processed columns.

## Real-World Application
Customer data may contain numerical and categorical information.
ColumnTransformer processes both appropriately before machine learning.
