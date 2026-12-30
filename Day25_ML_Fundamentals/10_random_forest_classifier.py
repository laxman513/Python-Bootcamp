print("Program Started")

from sklearn.datasets import load_iris
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score, confusion_matrix

# Load iris dataset
iris = load_iris()

# Separate measurements and species
X = iris.data
y = iris.target

print("Species names:")
print(iris.target_names)

#Split dataset
X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42,
    stratify=y
)

# Create Random Forest model
model = RandomForestClassifier(
    n_estimators=5,
    random_state=42
)

# Train model
model.fit(X_train, y_train)

# Predict flower species
y_pred = model.predict(X_test)

# Calculate accurancy
accurancy = accuracy_score(y_test, y_pred)

# Display Results
print("Random Forest accurancy:", accurancy)
print("Accurancy Percentage:", accurancy * 100)

print("\nSpecies order:")
print(iris.target_names)

# Confusion Matrix
print("\nConfusion Matrix:")
print(confusion_matrix(y_test, y_pred))

