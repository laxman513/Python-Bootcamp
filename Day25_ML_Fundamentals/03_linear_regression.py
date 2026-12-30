from sklearn.linear_model import LinearRegression

# House area in square feet
X = [
    [500],
    [750],
    [1000],
    [1250],
    [1500]
]

# House prices
y = [
    100000,
    150000,
    200000,
    250000,
    300000
]

# Create a model
model = LinearRegression()

# Train model
model.fit(X, y)

# Predict price for 1750 sq ft House
predicted_price = model.predict([[1750]])

print("House area: 1750 sq ft:")
print("Predicted Price:", predicted_price)

print("\nModel coefficient:", model.coef_[0])
print("Model intercept:", model.intercept_)