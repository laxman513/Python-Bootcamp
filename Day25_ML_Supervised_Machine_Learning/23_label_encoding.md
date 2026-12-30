
# Program 23: Label Encoding

## Objective
Convert categorical text data into numerical values.

## Important Concepts

### LabelEncoder
Scikit-learn tool that converts categories into integer labels.

Example:
- Bangalore = 0
- Chennai = 1
- Hyderabad = 2

The exact mapping is determined by the encoder's class ordering.

### fit_transform()
- fit() learns the unique categories.
- transform() converts categories into numbers.
- fit_transform() performs both operations.

### classes_
Displays the unique categories learned by the encoder.

### zip()
Combines two sequences item by item.

## Important Note
Label encoding assigns numbers to categories.
For nominal categories such as cities, these numbers may incorrectly suggest an order.

OneHotEncoder is often more suitable for nominal input features.
We will learn it in the next program.
