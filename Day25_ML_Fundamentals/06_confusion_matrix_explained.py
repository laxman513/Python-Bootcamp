from sklearn.metrics import confusion_matrix

# Actual flower species
y_test = [0, 0, 1, 1, 2, 2]

# Model predictions
y_pred = [0, 0, 1, 2, 2, 1]

# Generate confusion matrix
cm = confusion_matrix(y_test, y_pred)

print("Confusion Matrix:")
print(cm)

print("\nCorrect predictions:", sum(
    actual == predicted
    for actual, predicted in zip(y_test, y_pred)
))

print("Total predictions:", len(y_test))