
# Program 10: Random Forest Classifier

## Objective
Predict flower species using multiple Decision Trees.

## What is Random Forest?

Random Forest is a Machine Learning algorithm.

It combines multiple Decision Trees.

Each tree makes a prediction.
The forest uses majority voting to decide the final prediction.

## Important concepts

### 1. RandomForestClassifier

Used to create a Random Forest classification model.

### 2. n_estimators=5

Creates 5 decision trees in the Random Forest.

### 3. random_state=42

Helps make the model's random behaviour reproducible.

### 4. fit()

Trains the Random Forest using training data.

### 5. predict()

Predicts the species of test flowers.

### 6. accuracy_score()

Calculates how many predictions are correct.

## Real-world example

Imagine five doctors examining a patient.

Each doctor gives an opinion.
The majority opinion becomes the final decision.

Random Forest works similarly, using Decision Trees instead of doctors.

## Interview Questions

Q1. What is Random Forest?

Answer: An ensemble learning algorithm that combines multiple Decision Trees.

Q2. What is n_estimators?

Answer: It specifies the number of Decision Trees in the forest.

Q3. What is the difference between Decision Tree and Random Forest?

Answer:
Decision Tree uses one tree.
Random Forest combines multiple trees and uses majority voting.

Q4. What is ensemble learning?

Answer: Combining multiple models to make predictions.
