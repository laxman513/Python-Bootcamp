# Program 02 — Training and Testing Datasets

## Objective
Understand why we divide a dataset into training and testing data.

## Concepts
- Training dataset
- Testing dataset
- train_test_split()
- random_state
- test_size

## Explanation
A model should be tested using data it has not seen during training.

train_test_split() divides the dataset into two parts:
- Training data: used to teach the model.
- Testing data: used to evaluate the model.

test_size=0.2 means 20% of the data is used for testing.

random_state=42 makes the split reproducible.

## Real-world example
A bank trains a model using historical loan applications and tests it on separate applications.

## Expected output
Total records: 150
Training records: 120
Testing records: 30

## Run
python 02_train_test_split.py

## Interview questions

1. Why do we split data?
   - To evaluate performance on unseen data.

2. What is overfitting?
   - When a model learns training data too closely and performs poorly on unseen data.

3. What does test_size=0.2 mean?
   - 20% of the dataset is reserved for testing.

4. Why use random_state?
   - To reproduce the same split.

5. Should test data be used to train the model?
   - No. It should remain separate for unbiased evaluation.