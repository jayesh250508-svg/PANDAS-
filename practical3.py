# Mergign two DataFrame 
import pandas as pd 

df = pd.DataFrame({
    "name" : ["harry", "rohan"],
    "marks" : [100,53]
})

df2 =  pd.DataFrame({
    "name" : ["jayesh", "lokesh"],
    "roll no" : [101,102,]
})

print(df)
print(df2)

Merge = pd.merge(df, df2, how="outer")
print(Merge)