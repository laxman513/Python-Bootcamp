
# Program 29 - Saving and Loading a Machine Learning Model

## Objective
Learn how to save a trained ML model and reuse it later.

## Library
Joblib

## Important Functions

### joblib.dump()
Saves a trained model into a file.

### joblib.load()
Loads a previously saved model.

### .pkl file
A file commonly used to store Python objects,
including trained Machine Learning models.

## Real-World Example
An online shopping company trains a customer
purchase prediction model.

Instead of training the model every time the
application starts, it saves the model and
loads it whenever predictions are required.

## Important Difference

model.fit()
- Trains the model.

joblib.dump()
- Saves the trained model.

joblib.load()
- Loads the saved model.

model.predict()
- Makes predictions.

## Run
python .\29_save_load_ml_model.py
