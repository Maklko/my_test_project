# Task 1

def apply_discount(price, discount_percent=5):
    if discount_percent > 60 or discount_percent <= 0:
        print("Discount should not exceed 60% or less than or equal to 0%.")
        return price
    return price*discount_percent/100


discounted_price = apply_discount(1000, 10)
print("Discounted Price  on 1000 : ", discounted_price)
discounted_price = apply_discount(500)
print("Discounted Price  on 500 : ", discounted_price)

# Task 2


def factorial(num):
    if num < 0:
        print("Negative number is not allowed.")
        return False
    elif num == 0 or num == 1:
        return 1
    else:
        return num*factorial(num-1)


number = 5
fact = factorial(number)
print(f"Factorial of {number} : {fact}")
number = 0
fact = factorial(number)
print(f"Factorial of {number} : {fact}")
number = -3
fact = factorial(number)
print(f"Factorial of {number} : {fact}")

# Task 3


def gst(price): return price*1.18


print(gst(100))
def gst_disc(price, discount): return (price - price*discount/100)*1.18


print(gst_disc(1000, 10))

# Task 4
prices = [100, 250, 400, 1200, 50]
print("Original Price : ", prices)
prices_with_gst = list(map(lambda price: price*1.18, prices))
print("Price after GST : ", prices_with_gst)

# Task 5
prices = [100, 250, 400, 1200, 50, 2000, 850]
prices_less_than_500 = list(filter(lambda price: price <= 500, prices))
prices_greater_than_500 = list(filter(lambda price: price > 500, prices))
print("Prices greater than 500 : ", prices_greater_than_500)
print("Prices less than or equal to 500 : ", prices_less_than_500)

# Task 6


def process_prices(prices):
    discounted_prices = list(map(lambda price: price*0.9, prices))
    filtered_prices = list(
        filter(lambda price: price > 300, discounted_prices))
    return discounted_prices, filtered_prices


prices_list = [100, 500, 900, 50, 750]
dis_list, filter_list = process_prices(prices_list)
print("Original Prices List : ", prices_list, "\nDiscounted Price List : ",
      dis_list, "\nFiltered Prices List : ", filter_list)

# Task 7


def add_price(price_list, price):
    price_list.append(price)
    return price_list


def get_average_price(price_list):
    if len(price_list) == 0:
        return 0
    else:
        return sum(price_list)/len(price_list)


def get_max_price(price_list):
    if len(price_list) == 0:
        return 0
    else:
        return max(price_list)


price_list = []
while True:
    user_choice = input(
        "Press 1 : To Add price. \nPress 2 : To Show Average of prices. \nPress 3 : To Show highest price. \nPress q : To Quit\n")
    if user_choice == '1':
        price = float(input("Enter the price : "))
        price_list = add_price(price_list, price)
        print("Price List : ", price_list)
    elif user_choice == '2':
        print("Average Price : ", get_average_price(price_list))
    elif user_choice == '3':
        print("Maximum Price : ", get_max_price(price_list))
    elif user_choice == 'q' or user_choice == 'Q':
        print("Exiting the program.")
        break
    else:
        print("Invalid Input.")
