# Task1
import os
sales = [1200, 450, 980, 1500, 3000]
f = open("sales_data.txt", "w")
for sale in sales:
    f.write(str(sale))
    f.write("\n")
f.close()
f = open("sales_data.txt", "r")
content = f.read()
print(content)
f.close()

# Task 2
f = open("sales_data.txt", "r")
content = f.read()
print(content)
f.close()
f = open("sales_data.txt", "r")
content = f.readline()
print(content)
f.close()
f = open("sales_data.txt", "r")
content = f.readlines()
content = list(map(lambda data: int(data), content))
print(content)
f.close()

# Task3
f = open("sales_data.txt", "a")
f.write('5000')
f.write('\n')
f.write('2500')
f.write('\n')
f.write('1700')
f.write('\n')
f.close()
f = open("sales_data.txt", "r")
content = f.read()
print(content)
f.close()

# Task 4
f = open("sales_data.txt", "r")
sales = f.readlines()
f.close()
sales = list(map(lambda sale: int(sale), sales))
print("Total Sales : ", sum(sales))
print("Highest Sale : ", max(sales))
print("Lowest Sale : ", min(sales))
print("Average Sale : ", sum(sales)/len(sales))

# Task 5
i = 1
f = open("products.txt", "w")
while i <= 3:
    product_name = input(f"Enter the {i} product name : ")
    product_price = int(input(f"Enter the {i} product price : "))
    f.write(f"{product_name} | {product_price}\n")
    i += 1
f.close()
f = open("products.txt", "r")
content = f.read()
print(content)
f.close()

# Task 6
fileName = input("Enter the file name want to open : ")
if (os.path.exists(fileName)):
    f = open(fileName, "r")
    content = f.read()
    print(content)
else:
    print("File not found. Please check the filename.")

# Task 7
prices = {"Mouse": 500, "Keyboard": 800,
          "Monitor": 7000, "Pendrive": 400, "Camera": 5000}
discount_percent = float(input("Enter the discount percentage : "))
f = open("discount_report.txt", "w")
for product_name, product_price in prices.items():
    discounted_price = product_price*(1 - (discount_percent/100))
    f.write(f"{product_name} | {product_price} | {discounted_price}\n")
f.close()
f = open("discount_report.txt", "r")
content = f.read()
print(content)
f.close()
