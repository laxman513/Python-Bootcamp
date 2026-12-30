
# Program 16: Voting Classifier

## Objective
Combine multiple machine learning algorithms to make predictions.

## Concept
A Voting Classifier is an ensemble learning technique.

It combines predictions from multiple classification models.

## Algorithms used
1. Logistic Regression
2. Decision Tree
3. Naive Bayes

## Important parameters

- estimators: List of models to combine.
- voting="hard": Selects the majority prediction.
- max_iter=200: Maximum iterations for Logistic Regression.

## Real-world example
Imagine three doctors giving their opinions.
The majority opinion becomes the final decision.

## Important functions

- fit(): Trains the combined model.
- predict(): Predicts the classes.
- accuracy_score(): Calculates accuracy.
- confusion_matrix(): Shows correct and incorrect predictions.

## Interview questions

1. What is an Ensemble Model?
   An ensemble model combines multiple models to improve predictions.

2. What is a Voting Classifier?
   It combines predictions from multiple classification algorithms.

3. What is hard voting?
   It selects the class receiving the majority of votes.

4. What is soft voting?
   It averages predicted class probabilities and selects the class with the highest average probability.
