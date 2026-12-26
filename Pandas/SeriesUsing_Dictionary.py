import pandas as pd

data = {'a': 20, 'b': 40, 'c': 60, 'd': 80, 'e': 100}

series_dict = pd.Series(data)
print("Series from Dictionary:\n", series_dict)
print(type(series_dict))
print("Index of Series:\n", series_dict.index)