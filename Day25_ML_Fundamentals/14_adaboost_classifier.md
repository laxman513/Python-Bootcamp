
# Program 14 - AdaBoost Classifier

## Objective
Understand and implement AdaBoost classification.

## What is AdaBoost?
AdaBoost means Adaptive Boosting.

It is an ensemble learning algorithm that combines multiple weak learners.

It gives more importance to incorrectly classified training examples so subsequent learners can focus on them.

## Real-world example
A system that identifies fraudulent transactions can use boosting algorithms to improve classification performance.

## Important code

### Import
from sklearn.ensemble import AdaBoostClassifier

### Create model
model = AdaBoostClassifier(
    n_estimators=50,
    learning_rate=1.0,
    random_state=42
)

### Train
model.fit(X_train, y_train)

### Predict
y_pred = model.predict(X_test)

## Important concepts
- Adaptive Boosting
- Ensemble learning
- Weak learners
- Sample weights
- n_estimators
- learning_rate

## Interview Questions

### 1. What is AdaBoost?
An ensemble algorithm that combines weak learners and gives greater importance to previously misclassified training examples.

### 2. What does AdaBoost stand for?
Adaptive Boosting.

### 3. What is a weak learner?
A simple model that performs only slightly better than random guessing.

### 4. What is n_estimators?
The number of boosting stages.

### 5. What is the difference between AdaBoost and Random Forest?
Random Forest builds independent decision trees. AdaBoost builds learners sequentially, adapting the weights of training examples based on previous mistakes.

## Run command
python .\14_adaboost_classifier.py
