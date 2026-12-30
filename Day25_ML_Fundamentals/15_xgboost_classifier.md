
# Program 15 - XGBoost Classifier

## Objective
Understand and implement XGBoost classification.

## What is XGBoost?
XGBoost stands for Extreme Gradient Boosting.

It is an optimized gradient boosting algorithm that builds decision trees sequentially to improve predictions.

## Real-world applications
- Fraud detection
- Credit risk prediction
- Customer churn prediction
- Sales prediction

## Important code

### Import
from xgboost import XGBClassifier

### Create model
model = XGBClassifier(
    n_estimators=100,
    learning_rate=0.1,
    max_depth=3,
    random_state=42,
    eval_metric="mlogloss"
)

### Important parameters

- n_estimators: Number of boosting stages.
- learning_rate: Contribution strength of each stage.
- max_depth: Maximum depth of each tree.
- random_state: Helps reproduce results.
- eval_metric: Evaluation metric used during training.

## Interview Questions

### 1. What is XGBoost?
An optimized gradient boosting algorithm.

### 2. What does XGBoost stand for?
Extreme Gradient Boosting.

### 3. What is max_depth?
It controls the maximum depth of each decision tree.

### 4. What is learning_rate?
It controls the contribution of each boosting stage.

### 5. Where is XGBoost used?
Fraud detection, credit scoring, customer churn and many other prediction tasks.

## Run command
python .\15_xgboost_classifier.py
