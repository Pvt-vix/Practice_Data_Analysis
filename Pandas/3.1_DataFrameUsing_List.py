import pandas as pd 

data = [
    {'Name': 'Viraj', 'Age':23, 'City':'Pune'},
    {'Name': 'Rohit', 'Age':25, 'City':'Mumbai'},
    {'Name': 'Sagar', 'Age':30, 'City':'Delhi'},
    {'Name': 'Ramesh', 'Age':28, 'City':'Bangalore'},
    {'Name': 'Rahul', 'Age':35, 'City':'Chennai'}

]

df = pd.DataFrame(data)
print("DataFrame:\n", df)
print(type(df))