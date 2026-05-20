import pandas as pd
data = [
    ["Apple", 30, 100],
    ["Banana", 20, 150],
    ["Orange", 25, 80],
    ["Mango", 60, 60],
    ["Banana", 45, 90],
    ["Orange", 35, 54],

]
df = pd.DataFrame(data, columns=["Product", "Price", "Sales"])

print(df.head()) #查看前5筆
print()

print(df.tail()) #查看後5筆
print()

print(df.shape) #列與欄
print()

print(df.columns) #欄位名稱
print()

print(df.dtypes)
print()

print(df.count())
print()

data2 = df.describe().round(2)
print(data2)

data2.to_csv("0520_stock2.csv")