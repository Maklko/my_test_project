import matplotlib as mp
import pandas as pd
# Task 1
marks = [78, 85, 90, 66, 72]
pd_series = pd.Series(marks)
print(pd_series)
print("First Element : ", pd_series[0])
print("Last Two element : ", pd_series.tail(2))

# Task 2
pd_series += 5
print(pd_series)
pd_series -= 2
print(pd_series)
pd_series *= 1.05
print(pd_series)
pd_series /= 2
print(pd_series)

pd_series = pd_series*2/1.05 + 2 - 5

# Task 3
print("Maximum Marks : ", pd_series.max())
print("Minimum Marks : ", pd_series.min())
print("Sum of all Marks : ", pd_series.sum())
print("Mean Marks : ", pd_series.mean())
student_status = pd.Series(list(
    map(lambda x: "Pass" if x >= 70 else "Fail", pd_series)))
print("Student Status : ", student_status)
print("No. of Student : ", student_status.value_counts())

# Task 4
students = {
    "Name": ["Amit", "Neha", "Rahul", "Sneha", "Pooja"],
    "Marks": [78, 85, 90, 66, 72],
    "Subject": ["Math", "Math", "Science", "Science", "Math"]
}
df_students = pd.DataFrame(students)
print(df_students.head(3))
print(df_students.tail(2))
print("Shape of DataFrame : ", df_students.shape)
print("Column Names : ", df_students.columns)

# task 5
print("DataFrame Info : ", df_students.info())
print("DataFrame Description : ", df_students.describe())
print(df_students.head())
print(df_students.tail())
df_sorted_students = df_students.sort_values("Marks")
print(df_sorted_students)
df_sorted_students.reset_index(inplace=True, drop=True)
print(df_sorted_students)

# Task 6
print("Students who scored more than 75 marks : \n",
      df_sorted_students[(df_sorted_students["Marks"] > 75)])
print("Students who belonging to subject Math : \n",
      df_sorted_students[(df_sorted_students["Subject"] == "Math")])
print("Students who scored more than average marks : \n",
      df_sorted_students[(df_sorted_students["Marks"] > df_sorted_students["Marks"].mean())])
print("Students who failed : \n",
      df_sorted_students[(df_sorted_students["Marks"] < 70)])

# Task 7
print("Average Marks per subject : ",
      df_sorted_students.groupby("Subject")["Marks"].mean())
print("Number of student per subject : ",
      df_sorted_students.groupby("Subject")["Marks"].count())
print("Maximum Marks per subject : ",
      df_sorted_students.groupby("Subject")["Marks"].max())

# Task 8
df_students.plot(x="Name", y="Marks", kind="bar")
df_students.plot(x="Name", y="Marks")
df_students.plot(kind="hist", ylabel="Students")

# Task 9
sales = {
    "Day": ["Mon", "Tue", "Wed", "Thu", "Fri"],
    "Revenue": [1200, 1500, 900, 2000, 1800]
}
df_sales = pd.DataFrame(sales)
print("Total revenue : ", df_sales["Revenue"].sum())
print("Average Daily revenue : ", df_sales["Revenue"].mean())
print("Highest Revenue : ", df_sales["Revenue"].max(
), ", Lowest Revenue : ", df_sales["Revenue"].min())
print("Days where revenue > average :\n", df_sales[(
    df_sales["Revenue"] > df_sales["Revenue"].mean())]["Day"])
df_sales.plot(x="Day", y="Revenue", kind="bar")
