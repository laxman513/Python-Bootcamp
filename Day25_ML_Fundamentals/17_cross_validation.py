
from sklearn.datasets import load_iris
from sklearn.model_selection import cross_val_score, StratifiedKFold
from sklearn.ensemble import RandomForestClassifier

# Load dataset
iris = load_iris()

X = iris.data
y = iris.target

# Create model
model = RandomForestClassifier(
    n_estimators=100,
    random_state=42
)

# Create 5-fold cross-validation
cv = StratifiedKFold(
    n_splits=5,
    shuffle=True,
    random_state=42
)

# Perform cross-validation
scores = cross_val_score(
    model,
    X,
    y,
    cv=cv,
    scoring="accuracy"
)

# Display results
print("Accuracy for each fold:")
print(scores)

print("\nAverage Accuracy:")
print(scores.mean())

print("\nAverage Accuracy Percentage:")
print(scores.mean() * 100)
