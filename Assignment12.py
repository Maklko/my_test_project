import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

df = pd.read_csv('sales_data.csv')
df['Sale_Date'] = pd.to_datetime(df['Sale_Date'])
df["Sale_Month"] = df["Sale_Date"].dt.month_name()
df["Region"] = df["Region"].astype("category")
df["Product_Category"] = df["Product_Category"].astype("category")
df["Payment_Method"] = df["Payment_Method"].astype("category")
df["Sales_Channel"] = df["Sales_Channel"].astype("category")
df["Sales_Channel"] = df["Sales_Channel"].astype("category")
df["Customer_Type"] = df["Customer_Type"].astype("category")

# Task 1
sns.relplot(data=df, x="Region", y="Quantity_Sold",
            hue="Customer_Type", kind="line")
plt.show()
sns.relplot(data=df, x="Region", y="Quantity_Sold",
            hue="Customer_Type", kind="scatter")
plt.show()

# Task 2
sns.lineplot(data=df, x="Sale_Month", y="Quantity_Sold")
plt.show()
sns.scatterplot(data=df, x="Sale_Month", y="Quantity_Sold")
plt.show()
sns.relplot(data=df, x="Sale_Date", y="Quantity_Sold",
            kind="line", col="Customer_Type")
plt.xticks(rotation="vertical")
plt.show()

# Task 3
sns.histplot(data=df, x="Discount")
plt.show()
sns.kdeplot(data=df, x="Discount")
plt.show()
sns.rugplot(data=df, x="Discount")
plt.show()
sns.histplot(data=df, x="Discount", kde=True)
plt.show()

# Task 4
sns.histplot(data=df, x="Discount", y="Quantity_Sold")
plt.show()
sns.kdeplot(data=df, x="Discount", y="Quantity_Sold")
plt.show()

# Task 5
sns.pairplot(data=df)
plt.show()
df_new = df[['Quantity_Sold', 'Discount']]
sns.heatmap(data=df_new)
plt.show()

# task 6
sns.barplot(data=df, x="Region", y="Quantity_Sold")
plt.show()
sns.boxplot(data=df, x="Region", y="Quantity_Sold")
plt.show()
sns.violinplot(data=df, x="Region", y="Quantity_Sold")
plt.show()
sns.countplot(data=df, x="Region")
plt.show()

# Task 7
sns.regplot(data=df, x="Sales_Amount", y="Discount")
plt.show()
df_tips = sns.load_dataset("tips")
sns.lmplot(data=df_tips, x="total_bill", y="tip", hue="sex")
plt.show()

# Task 8
sns.pairplot(data=df_tips)
plt.show()
sns.relplot(data=df_tips, x="total_bill", y="tip", kind='line', col="sex")
plt.show()
sns.catplot(data=df_tips, x="total_bill", y="tip", col="sex")
plt.show()
sns.displot(data=df_tips, x="total_bill", kind='hist', col="sex")
plt.show()
