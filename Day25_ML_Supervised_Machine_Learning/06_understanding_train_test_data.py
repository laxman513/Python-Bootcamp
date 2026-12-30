from sklearn.datasets import load_iris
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

# Display dataset sizes
print("Original dataset:", X.shape)
print("Training features:", X_train.shape)
print("Testing features:", X_test.shape)

print("\nTraining labels:", y_train.shape)
print("Testing labels:", y_test.shape)

# Display one training example
print("\nFirst training flower:")
print("Measurements:", X_train[0])
print("Species number:", y_train[0])
print("Species name:", iris.target_names[y_train[0]])

# Display one testing example
print("\nFirst testing flower:")
print("Measurements:", X_test[0])
print("Actual species number:", y_test[0])
print("Actual species name:", iris.target_names[y_test[0]])