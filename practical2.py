import pandas as pd

df = pd.read_csv("Employee_practice - Sheet1.csv")
# print(df.head())
# print(type(df))
# DropNan = df.dropna()
#print(DropNan)
# df["Salary"]  = df["Salary"].fillna(10000)
# print(df)
INFO = df.info()
print(INFO)
print(df.dtypes)
print(df.to_csv("export.csv", index = False))