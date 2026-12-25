import pandas as pd

symetric = pd.Series([10,20,30,40,50,60,70])

right_skewed = pd.Series([10,11,12,13,14,15,100])

left_skewed = pd.Series([1,86,87,88,89,90,91])

print("Symetric Skewness", round(symetric.skew(), 2))

print("Right Skewness", round(right_skewed.skew(), 2))

print("Left Skewness", round(left_skewed.skew(), 2))