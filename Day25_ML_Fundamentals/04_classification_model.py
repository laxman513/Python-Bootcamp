from sklearn.datasets import load_iris
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import train_test_split

# Load dataset
iris = load_iris()

X = iris.data
y = iris.target

# Split dataset
X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42,
    stratify=y
)

# Create model
model = LogisticRegression(max_iter=200)

# Train model
model.fit(X_train, y_train)

print("First five testing records:")
print(X_test[:5])

print("\nFirst testing record:")
print(X_test[0])

print("\nActual category number:")
print(y_test[0])

print("\nActual category name:")
print(iris.target_names[y_test[0]])

# Select first unseen flower
flower = X_test[0]

# Predict its category
prediction = model.predict([flower])

# Get probability for each category
probabilities = model.predict_proba([flower])[0]

# Convert numeric predictions into names
actual_name = iris.target_names[y_test[0]]
predicted_name = iris.target_names[prediction[0]]

print("Flower measurements:", flower)

print("\nActual flower:", actual_name)
print("Predicted flower:", predicted_name)

print("\nPrediction probabilities:")

for name, probability in zip(iris.target_names, probabilities):
    print(f"{name}: {probability * 100:.2f}%")