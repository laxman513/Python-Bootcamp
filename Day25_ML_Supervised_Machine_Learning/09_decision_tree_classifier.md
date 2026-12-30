
# Program 09 - Decision Tree Classifier

## Objective
Classify Iris flowers using a Decision Tree algorithm.

## Concepts Learned
1. Decision Tree
2. Root node
3. Branches
4. Leaf node
5. max_depth
6. Overfitting
7. Model training and prediction
8. Accuracy score

## How Decision Tree Works
A Decision Tree makes predictions by asking questions
about the input features.

The algorithm learns these questions from training data.

## Important Terms

### Root Node
The first question in the tree.

### Branch
A path based on the answer to a question.

### Leaf Node
The final prediction.

### max_depth
Controls how deep the tree can grow.

### Overfitting
When a model memorises training data and performs
poorly on unseen data.

## Real-World Example
A bank can use a Decision Tree to evaluate whether
a loan application should be approved based on
customer information.

## Expected Output
Decision Tree Accuracy: approximately 0.96
Accuracy Percentage: approximately 96%

The exact result depends on the dataset and settings.

## Run Command
python .\09_decision_tree_classifier.py

## Interview Questions

### 1. What is a Decision Tree?
A supervised machine learning algorithm that makes
predictions using decision rules.

### 2. What is a Root Node?
The first decision point in a tree.

### 3. What is a Leaf Node?
The final prediction point.

### 4. What is max_depth?
It controls the maximum depth of the tree.

### 5. What is Overfitting?
When a model learns training data too closely
and performs poorly on new data.

### 6. Does a Decision Tree require StandardScaler?
Generally, no. Decision Trees do not depend on
distance calculations like KNN.
