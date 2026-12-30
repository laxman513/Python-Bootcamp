from sklearn.datasets import load_iris
from sklearn.model_selection import train_test_split
from sklearn.tree import DecisionTreeClassifier
from sklearn.metrics import accuracy_score, confusion_matrix

# Load Iris dataset
iris = load_iris()

# Separate measurements and species
X = iris.data
y = iris.target

# Split dataset
X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    stratify=y,
    random_state=42
)

# Create Decision Tree model
model = DecisionTreeClassifier(
    max_depth=3,
    random_state=42
)

# Train the model
model.fit(X_train, y_train)

# Predict flower species
y_pred = model.predict(X_test)

print("Number of test flowers:", len(X_test))
print("Number of predictions:", len(y_pred))
print("Predicted species:", y_pred)

# Calculate accurancy
accurancy = accuracy_score(y_test, y_pred)

# Display results
print("Decision Tree Accuracy:", accurancy)
print("Accuracy Percentage:", accurancy * 100)

print("\nConfusion Matrix:")
print(confusion_matrix(y_test, y_pred))
