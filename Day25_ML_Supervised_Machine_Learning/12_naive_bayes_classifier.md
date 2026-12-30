
# Program 12 - Naive Bayes Classifier

## Objective
Understand and implement the Naive Bayes classification algorithm.

## What is Naive Bayes?
Naive Bayes is a classification algorithm based on probability and Bayes' theorem.

It calculates the probability of an item belonging to a particular class.

## Real-world example
An email application can use Naive Bayes to classify emails as:
- Spam
- Not Spam

## Important Python code

### Import
from sklearn.naive_bayes import GaussianNB

### Create model
model = GaussianNB()

### Train
model.fit(X_train, y_train)

### Predict
y_pred = model.predict(X_test)

## What is GaussianNB?
GaussianNB is used when input features are continuous numerical values.

It assumes the features follow an approximately Gaussian (normal) distribution within each class.

## Important concepts
- Classification
- Probability
- Bayes' theorem
- Gaussian distribution
- Training and prediction

## Interview Questions

### 1. What is Naive Bayes?
A classification algorithm based on Bayes' theorem.

### 2. Why is it called Naive?
It assumes that features are conditionally independent given the class.

### 3. What is GaussianNB?
A Naive Bayes algorithm designed for continuous numerical features.

### 4. Give a real-world example.
Email spam classification.

## Run command
python .\12_naive_bayes_classifier.py
