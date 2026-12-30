
# Program 25: Ordinal Encoding

## Objective
Convert ordered categorical data into numerical values.

## Important Concepts

### Ordinal Encoding
Used when categories have a meaningful order.

Example:
- Low = 0
- Medium = 1
- High = 2

### OrdinalEncoder
Scikit-learn tool for encoding ordered categories.

### categories
Specifies the exact category order.

### fit_transform()
Learns the categories and converts them into numerical values.

### Important Difference

Label Encoding:
Assigns integer labels to categories.

One-Hot Encoding:
Creates separate columns for categories without a natural order.

Ordinal Encoding:
Assigns numbers according to a meaningful order.

## Real-World Applications
- Customer satisfaction
- Education levels
- Product quality
- Risk levels
