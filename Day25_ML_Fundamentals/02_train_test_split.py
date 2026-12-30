from sklearn.datasets import load_iris
from sklearn.model_selection import train_test_split

# Load the Iris dataset
iris = load_iris()

# Features and Target
X = iris.data
y = iris.target

# Split the dataset
X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42
)

print("Iris records:", len(X))
print("Training records:", len(X_train))
print("Testing records:", len(X_test))

print("\nTraining feature shape:", X_train.shape)
print("\nTest feature shape:", X_test.shape)