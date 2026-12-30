
# Program 28 - Predicting New Customers

## Objective
Use a trained Machine Learning model to predict
whether new customers will purchase a product.

## Concepts
1. New customer data
2. model.predict()
3. model.predict_proba()
4. Prediction probabilities
5. Handling unknown categories

## Important Difference

### predict()
Returns the predicted class:
- 0 = Will Not Purchase
- 1 = Will Purchase

### predict_proba()
Returns estimated probabilities for each class.

Example:
[0.30, 0.70]

- 30% probability of class 0
- 70% probability of class 1

## Real-World Example
An online shopping company can use customer information
to estimate the probability of a purchase.

## Important Note
Predictions are estimates based on the training data.
They are not guaranteed real-world outcomes.

## Run
python .\28_predict_new_customers.py
