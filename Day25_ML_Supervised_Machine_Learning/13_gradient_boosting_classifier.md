
# Program 13 - Gradient Boosting Classifier

## Objective
Understand and implement Gradient Boosting classification.

## What is Gradient Boosting?
Gradient Boosting is an ensemble learning algorithm.

It builds decision trees sequentially. Each new tree tries to improve the predictions by correcting errors from previous trees.

## Real-world example
A bank can use Gradient Boosting to predict whether a customer may default on a loan.

## Important code

### Import
from sklearn.ensemble import GradientBoostingClassifier

### Create model
model = GradientBoostingClassifier(
    n_estimators=100,
    learning_rate=0.1,
    random_state=42
)

### Train
model.fit(X_train, y_train)

### Predict
y_pred = model.predict(X_test)

## Important concepts
- Ensemble learning
- Sequential decision trees
- Boosting
- n_estimators
- learning_rate

## Interview Questions

### 1. What is Gradient Boosting?
An ensemble algorithm that builds models sequentially to reduce prediction errors.

### 2. What is n_estimators?
The number of boosting stages or trees.

### 3. What is learning_rate?
It controls the contribution of each boosting stage.

### 4. What is the difference between Random Forest and Gradient Boosting?
Random Forest builds trees independently and combines their predictions. Gradient Boosting builds trees sequentially, with each stage improving the previous model.

## Run command
python .\13_gradient_boosting_classifier.py
