import pandas as pd

df = pd.read_csv('data.csv')
print(type(df))

print("First 5 rows:\n",df.head(5))  
print("Last 5 rows:\n",df.tail(5))
print("DataFrame Info:\n",df.info())
print("DataFrame Description:\n",df.describe())
print("Sales Data:\n",df['Sales'])
print("First Row:\n",df.loc[0])
print("First Row (by index):",df.iloc[0])
