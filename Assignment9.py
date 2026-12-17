import numpy as np
# Task1
arr1 = np.arange(1, 11)
print("Array 1 Shape : ", arr1.shape)
print("Array 1 Data Type : ", arr1.dtype)
arr2 = np.arange(1, 10).reshape(3, 3)
print("Array 2 Shape : ", arr2.shape)
print("Array 2 Data Type : ", arr2.dtype)
arr3 = np.array([10, 20, 30, 40, 50])
print("Array 3 Shape : ", arr3.shape)
print("Array 3 Data Type : ", arr3.dtype)

# Task2
A = np.array([10, 20, 30, 40])
B = np.array([1, 2, 3, 4])
print("A = ", A, "\nB = ", B)
print("A + B = ", A+B)
print("A - B = ", A-B)
print("A x B = ", A*B)
print("A / B = ", A/B)
print("square of A = ", A**2)

# Task3
values = np.array([2, 4, 6, 8, 10])
print("Values : ", values)
print("Square root of Values : ", np.sqrt(values))
print("Exponential of Values : ", np.exp(values))
print("Log of Values : ", np.log(values))
print("Cumulative sum of element of Values : ", np.sum(values))

# Task4
data = np.array([[10, 20, 30], [40, 50, 60], [70, 80, 90]])
print("Data : ", data)
print("Row-wise sum : ", np.sum(data, axis=1))
print("Column-wise sum : ", np.sum(data, axis=0))
print("Max Value : ", np.max(data))
print("Min Value : ", np.min(data))
print("Overall mean : ", np.mean(data))

# Task 5
marks = np.array([78, 85, 90, 66, 72, 88, 95, 60])
print("Marks : ", marks)
print("Mean : ", np.mean(marks))
print("Median : ", np.median(marks))
print("Variance : ", np.var(marks))
print("Standard Deviation : ", np.std(marks))
print("Range : ", np.max(marks)-np.min(marks))

# Task 6
sorted_marks = np.sort(marks)
print("Sorted Marks : ", sorted_marks)
# Location formula :P/100 x (n+1)
percentile_list = [25, 50, 75]
for percentile in percentile_list:
    mark_index = percentile*(1+sorted_marks.size)/100 - 1
    if mark_index < 0:
        mark_index = 0
    first_mark_index = int(np.floor(mark_index))
    second_mark_index = int(np.ceil(mark_index))
    mark_at_percentile = sorted_marks[first_mark_index] + (mark_index-first_mark_index)*(
        sorted_marks[second_mark_index] - sorted_marks[first_mark_index])
    print(f"{percentile}th percentile mark : {mark_at_percentile}")
average_mark = np.average(sorted_marks)
count = 0
for mark in sorted_marks:
    if mark >= average_mark:
        count += 1
print("No. of student scored above average marks : ", count)


# Task 7
sales = np.array([1200, 1500, 900, 2000, 1800, 1700, 1600])
print("Total weekly sales : ", np.sum(sales))
average_weekly_sale = np.average(sales)
print("Average weekly sale : ", average_weekly_sale)
print("Highest Sales : ", np.max(sales), "& Lowest Sales : ", np.min(sales))
print("Standard Deviation of Sales : ", np.std(sales))
count = 0
for sale in sales:
    if sale >= average_weekly_sale:
        count += 1
print("No. of days sales are above average : ", count)
