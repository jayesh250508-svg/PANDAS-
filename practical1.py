import pandas as pd

df = pd.read_csv("Employee - Sheet1.csv")
order = {
    "name" : ["jayesh", "lokesh", "pooja", "savita", "shyamsunder"],
    "product" : ["laptop", "computer", "tv", "mobile", "tv"],
    "price" : [45000, 150000, 20000, 15000, 20000]
}


df1 = pd.DataFrame(order)
# print("Order Dataframe:")
# print(df1)
# print("Employee Dataframe:")
# print(df)
# print(type(df1))
# print(df.head(2))
# print(df.tail(1))
# print(df.dtypes)
# print(df.info())

#DAta selection
print(df["Name"])
print(df1[["name","product",]])
print(df.iloc[0])