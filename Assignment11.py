import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

# Task 1
df = pd.read_csv('sales_data.csv')
df['Sale_Date'] = pd.to_datetime(df['Sale_Date'])
df["Sale_Month"] = df["Sale_Date"].dt.month_name()
data = df.groupby(df['Sale_Month'])['Sales_Amount'].sum()
data.index = pd.CategoricalIndex(data.index, categories=[
                                 "January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December"], ordered=True)
data.sort_index(inplace=True)
plt.figure(figsize=(10, 6))
plt.title("Sales over Months", color="Green")
plt.xlabel("Month")
plt.ylabel("Sale")
plt.grid()
plt.plot(data.index, data.values, color="red", marker="o")
plt.xticks(rotation='vertical')
plt.show()

# Task2
data2 = df.groupby("Sale_Month")["Quantity_Sold"].sum()
data2.index = pd.CategoricalIndex(data2.index, categories=[
                                  "January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December"], ordered=True)
data2.sort_index(inplace=True)
plt.figure(figsize=(10, 6))
plt.title("Quantity Sold over Months", color="Green")
plt.xlabel("Month")
plt.ylabel("Quantity Sold")
plt.grid()
plt.scatter(data2.index, data2.values, color="red")
plt.xticks(rotation='vertical')
plt.show()

# Task 3
Qty_Sold_by_Reg = df.groupby('Region')['Quantity_Sold'].sum()
plt.figure(figsize=(10, 6))
plt.title("Quantity Sold in each Region", color="red")
plt.xlabel("Region")
plt.ylabel("Quantity Sold")
plt.grid()
plt.bar(Qty_Sold_by_Reg.index, Qty_Sold_by_Reg.values)
plt.show()
plt.barh(Qty_Sold_by_Reg.index, Qty_Sold_by_Reg.values)
plt.show()

# Task 4
Qty_Sold_by_Reg = df.groupby('Region')['Quantity_Sold'].sum()
Sales_by_reg = df.groupby('Region')['Sales_Amount'].sum()
plt.figure(figsize=(10, 6))
plt.title("Quantity Sold in each Region", color="red")
plt.xlabel("Region")
plt.ylabel("Quantity Sold")
plt.grid()
x = np.arange(len(Sales_by_reg.index))
plt.bar(x-0.125, Qty_Sold_by_Reg.values, color="red", width=0.25)
plt.bar(x+0.125, Sales_by_reg.values/100, color="green", width=0.25)
plt.xticks(x, Sales_by_reg.index)
plt.show()

# Task 5
Qty_Sold_by_Reg = df.groupby('Region')['Quantity_Sold'].sum()
Sales_by_reg = df.groupby('Region')['Sales_Amount'].sum()
plt.figure(figsize=(10, 6))
plt.title("Quantity Sold in each Region", color="red")
plt.xlabel("Region")
plt.ylabel("Quantity Sold and sales")
plt.grid()
plt.bar(Sales_by_reg.index, Sales_by_reg.values/100,
        color="green", width=0.25, label="Sales")
plt.bar(Qty_Sold_by_Reg.index, Qty_Sold_by_Reg.values,
        color="red", width=0.25, bottom=Sales_by_reg.values/100, label="Quantity")
plt.legend()
plt.show()

# Task 6
df.sort_values("Quantity_Sold", inplace=True)
data = df.groupby("Quantity_Sold")["Discount"].sum()
plt.title("Quantity vs Discount")
plt.xlabel("Quantity")
plt.ylabel("Discount")
plt.hist(data, bins=np.arange(100), log=True)
plt.show()

# Task 7
Qty_Sold_by_Reg = df.groupby('Region')['Quantity_Sold'].sum()
plt.figure(figsize=(10, 6))
plt.title("Quantity Sold in each Region", color="red")
plt.pie(Qty_Sold_by_Reg, labels=Qty_Sold_by_Reg.index, autopct="%0.1f%%")
plt.legend()
plt.show()
