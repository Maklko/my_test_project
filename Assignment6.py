# Task 1

try:
    numerator = int(input("Enter the numerator : "))
    denomenator = int(input("Enter the denomenator : "))
    result = numerator/denomenator
except ValueError as ve:
    print("Input should be integer.\n", ve)
except ZeroDivisionError as ze:
    print("Denomenator should not be ZERO.\n", ze)
else:
    print(f"{numerator}/{denomenator}={result}")
finally:
    print("Operation Complete.")

# Task 2
prices = [120, 350, 'abc', 500, -200, 800]
total = 0
for price in prices:
    try:
        price = int(price)
        if price <= 0:
            raise ValueError("Negative price not allowed")
    except ValueError as ve:
        print(ve)
    else:
        total += price
print("Total = ", total)

# Task 3


def check_age(age):
    if age < 1 or age > 120:
        raise ValueError("Age must be between 1 and 120")


try:
    age = int(input("Enter your age : "))
    check_age(age)
except ValueError as ve:
    print(ve)

filename = input("Enter the file name : ")
try:
    f = open(filename, "r")
except FileNotFoundError as fnf:
    print(fnf)
except PermissionError as pe:
    print(pe)
else:
    print(f.readline(), f.readline(), f.readline())
    f.close()
finally:
    print("File operation attempted.")

    # Task 5
cart = []
while True:
    choice = input("Enter price or q to exit : ")
    if choice == 'q' or choice == 'Q':
        break
    try:
        price = float(choice)
        if price < 0:
            raise ValueError("Price should not be negative.")
    except ValueError as ve:
        print(ve)
    else:
        cart.append(price)
print("Total Items : ", len(cart), "\nTotal Bill : ", sum(cart))
