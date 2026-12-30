
# Program 08 - K-Nearest Neighbors (KNN)

## Objective
Classify Iris flowers using the KNN algorithm.

## Concepts Learned
1. K-Nearest Neighbors
2. K value
3. Distance calculation
4. Majority voting
5. StandardScaler
6. Training and prediction
7. Accuracy score

## How KNN Works
KNN finds the nearest examples in the training dataset.

It checks the K nearest neighbors and uses majority voting
to predict the class.

## What is K?
K represents the number of neighbors considered.

Example:
- K = 1: Checks one neighbor.
- K = 3: Checks three neighbors.
- K = 5: Checks five neighbors.

## Why StandardScaler?
KNN uses distance calculations.
StandardScaler puts features on a comparable scale.

## Real-World Example
A doctor may compare a new case with similar previously
observed cases to help classify it.

## Expected Output
KNN Model Accuracy: approximately 0.96
Accuracy Percentage: approximately 96%

## Run Command
python .\08_knn_classification.py

## Interview Questions

### 1. What is KNN?
KNN is a supervised machine learning algorithm used
for classification and regression.

### 2. What does K represent?
K represents the number of nearest neighbors.

### 3. What is majority voting?
The class receiving the most votes among the selected
neighbors becomes the prediction.

### 4. Why is feature scaling important in KNN?
Because KNN uses distance calculations, features with
different scales can influence the result unequally.

### 5. Is KNN supervised or unsupervised?
KNN is a supervised learning algorithm.
