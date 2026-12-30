from sklearn.linear_model import LinearRegression

# Input data: study hours
X = [[1], [2], [3], [4], [5]]

# Expected output: exam marks
y = [35, 40, 50, 60, 70]

# Create the machine learning model
model = LinearRegression()

# Train the model
model.fit(X, y)

# Predict marks for a student who studies 6 hours
predicted_marks = model.predict([[8]])

print("Training data:")
print("Study hours:", [1, 2, 3, 4, 5])
print("Exam marks:", y)

print(
    f"\nPredicted marks for 8 study hours: "
    f"{predicted_marks[0]:.2f}"
)