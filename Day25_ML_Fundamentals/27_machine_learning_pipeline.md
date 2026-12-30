
# Program 27: Machine Learning Pipeline

## Objective
Combine preprocessing and machine learning into one workflow.

## Important Concepts

### Pipeline
Combines multiple processing steps into one object.

### ColumnTransformer
Applies different preprocessing to different columns.

### LogisticRegression
Classification algorithm used to predict whether a customer purchases.

### model.fit()
Automatically:
1. Learns preprocessing values from training data.
2. Transforms training data.
3. Trains the classifier.

### model.predict()
Automatically preprocesses test data using the learned preprocessing steps and predicts the result.

### Important Advantage
Preprocessing is learned from training data only.
This helps prevent data leakage.

## Expected Result
- 16 records for training.
- 4 records for testing.
- Predicted values containing 0 and 1.
- Accuracy between 0 and 1.

## Real-World Application
Customer purchase prediction using numerical and categorical information.
