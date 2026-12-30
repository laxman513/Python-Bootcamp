# Program 05 — Model Prediction and Evaluation

## Objective
Evaluate a classification model using standard performance metrics.

## Concepts
- Accuracy
- Confusion matrix
- Precision
- Recall
- F1-score
- Classification report

## Explanation
After training a model, we must evaluate how well it performs on unseen data.

Accuracy measures the proportion of correct predictions.

Precision measures how many predicted positive cases were actually positive.

Recall measures how many actual positive cases were correctly identified.

F1-score combines precision and recall.

A confusion matrix shows correct and incorrect predictions by class.

## Real-world example
A fraud detection model is evaluated to understand how many fraudulent transactions it identifies and how many legitimate transactions it incorrectly flags.

## Expected output
The program displays:
- Accuracy
- Confusion matrix
- Classification report

Exact metric values are produced by the program.

## Run
python 05_model_prediction_evaluation.py

## Interview questions

1. What is accuracy?
   - Correct predictions divided by total predictions.

2. What is precision?
   - True positives divided by predicted positives.

3. What is recall?
   - True positives divided by actual positives.

4. What is F1-score?
   - The harmonic mean of precision and recall.

5. Why can accuracy be misleading?
   - It can hide poor performance on minority classes in imbalanced datasets.

6. What is a confusion matrix?
   - A table comparing actual classes with predicted classes.