
# Program 24: One-Hot Encoding

## Objective
Convert categorical text data into separate numerical columns.

## Important Concepts

### One-Hot Encoding
Creates a separate column for each unique category.

Example:
City = Hyderabad

Bangalore = 0
Chennai = 0
Hyderabad = 1

### pandas.get_dummies()
Converts categorical columns into one-hot encoded columns.

### columns=["City"]
Specifies which column should be encoded.

### dtype=int
Ensures the encoded values are integers (0 and 1).

## Label Encoding vs One-Hot Encoding

Label Encoding:
- Converts each category into a number.
- Can accidentally suggest an order.

One-Hot Encoding:
- Creates separate columns.
- Does not imply numerical ordering between categories.

## Real-World Applications
- Customer city
- Product category
- Payment method
- Department
