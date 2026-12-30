
# Program 19: Feature Scaling

## Objective
Understand how to scale numerical features before training ML models.

## Concept
Feature scaling brings features with different numerical ranges to comparable scales.

## Scaling techniques

### 1. StandardScaler
Transforms data to approximately:
- Mean = 0
- Standard deviation = 1

### 2. MinMaxScaler
Usually transforms values into a range of 0 to 1.

## Important functions

- StandardScaler(): Creates a standard scaler.
- MinMaxScaler(): Creates a min-max scaler.
- fit_transform(): Learns scaling parameters and transforms data.

## Algorithms that commonly benefit from scaling
- KNN
- SVM
- Logistic Regression
- Neural Networks

Decision Trees and Random Forests generally do not require feature scaling.

## Real-world example
House area might be 1,500 while the number of bedrooms is 3.
Scaling helps prevent numerical magnitude from dominating distance-based calculations.

## Interview questions

1. What is Feature Scaling?
   Transforming features to comparable numerical scales.

2. What is StandardScaler?
   A technique that standardizes features using their mean and standard deviation.

3. What is MinMaxScaler?
   A technique that normally scales features between 0 and 1.

4. What is fit_transform()?
   It learns parameters from data and transforms the data.
