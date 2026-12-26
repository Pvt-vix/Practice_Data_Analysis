import pandas as pd

# what is Series in pandas?
#Series is a one-dimensional labeled array capable of holding any data type (integers, strings, floating point numbers, Python objects, etc.). It can be thought of as a column in a spreadsheet or a SQL table. Each element in a Series has an associated label, known as its index.

data = [10, 20, 30, 40, 50]

series = pd.Series(data)
print("Series:\n", series)