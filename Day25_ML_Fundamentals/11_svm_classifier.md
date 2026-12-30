
# Program 11: Support Vector Machine (SVM)

## Objective
Classify Iris flowers using Support Vector Machine.

## What is SVM?

SVM stands for Support Vector Machine.

It is a supervised Machine Learning algorithm.

It finds a boundary that separates different classes.

## Important concepts

### 1. SVC()

SVC means Support Vector Classifier.

It is used for classification problems.

### 2. StandardScaler()

Scales the input features so that they have comparable scales.

SVM is sensitive to feature scales.

### 3. make_pipeline()

Combines multiple processing steps into one pipeline.

Here it combines StandardScaler and SVC.

### 4. fit()

Trains the model using training data.

### 5. predict()

Predicts the flower species.

### 6. accuracy_score()

Calculates the percentage of correct predictions.

## Real-world example

Imagine separating two groups of people based on two measurements.

SVM tries to find a boundary that separates the groups with the largest possible margin.

## Interview Questions

Q1. What is SVM?

Answer: A supervised learning algorithm that finds a boundary to separate classes.

Q2. What is SVC?

Answer: Support Vector Classifier, used for classification.

Q3. What is a support vector?

Answer: A data point closest to the decision boundary that helps define it.

Q4. Why do we use StandardScaler with SVM?

Answer: Because SVM is sensitive to differences in feature scales.
