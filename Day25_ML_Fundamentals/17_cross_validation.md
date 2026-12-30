
# Program 17: Cross-Validation

## Objective
Evaluate a machine learning model using multiple train/test splits.

## Concept
Cross-validation checks whether a model performs consistently across different portions of a dataset.

## 5-Fold Cross-Validation
The dataset is divided into five folds.

In each round:
- Four folds are used for training.
- One fold is used for testing.

This process repeats five times.

## Important functions

- StratifiedKFold(): Creates stratified folds.
- cross_val_score(): Calculates scores across folds.
- scores.mean(): Calculates average accuracy.

## Important parameters

- n_splits=5: Number of folds.
- shuffle=True: Shuffles records before splitting.
- random_state=42: Makes the shuffle reproducible.
- scoring="accuracy": Evaluates using accuracy.

## Real-world example
Instead of conducting one exam, imagine evaluating students through five different tests.

## Interview questions

1. What is Cross-Validation?
   A technique to evaluate a model across multiple train/test splits.

2. What is 5-Fold Cross-Validation?
   The dataset is divided into five folds and the model is tested five times.

3. What is StratifiedKFold?
   It maintains approximately the same class distribution in each fold.

4. Why use Cross-Validation?
   To get a more reliable estimate of model performance.
