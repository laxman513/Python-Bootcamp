import numpy as np
import pandas as pd

marks = np.array([65, 70, 75, 80, 85, 85, 90, 95])

mean1 = marks.mean()
means2 = np.mean(marks)

median = np.median(marks)

mode = pd.Series(marks).mode()[0]

print("Mean1:", mean1)

print("Mean2:", means2)


