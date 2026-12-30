
# Program 18: Compare Models Using Cross-Validation

## Objective
Compare multiple machine learning algorithms using cross-validation.

## Models used
1. Decision Tree
2. Random Forest
3. SVM

## Important concepts

### Dictionary
A Python dictionary stores multiple models using names as keys.

### For loop
The for loop processes each model one at a time.

### Cross-validation
Each model is evaluated using five different test folds.

## Important functions

- models.items(): Returns dictionary key-value pairs.
- cross_val_score(): Evaluates a model using cross-validation.
- scores.mean(): Calculates average accuracy.

## Real-world example
Imagine comparing three candidates by giving each candidate five different tests.

Their average scores help us compare their performance.

## Interview questions

1. Why compare multiple ML models?
   To identify which algorithm performs better for a particular dataset.

2. What does models.items() do?
   It returns the key-value pairs from a dictionary.

3. Why use the same cross-validation folds?
   To make the model comparison fairer.

4. Does the most accurate model always perform best in production?
   No. Speed, reliability, maintainability and other factors also matter.
