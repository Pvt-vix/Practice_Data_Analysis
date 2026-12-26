import pandas as pd

data = [10, 20, 30, 40, 50]
index = ['a', 'b', 'c', 'd', 'e']

series_with_index = pd.Series(data, index=index)
print("Series with custome index : \n", series_with_index)