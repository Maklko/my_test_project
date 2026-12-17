
# Task1
try:
    order_amount = int(input("Enter the order amount (Integer Value): "))
    discount = 0
    if order_amount >= 2000:
        discount = 0.15
    elif order_amount >= 1500 and order_amount < 2000:
        discount = 0.10
    elif order_amount >= 1000 and order_amount < 1500:
        discount = 0.07
    else:
        discount = 0
    subtotal = order_amount*(1-discount)
    tax = subtotal*0.05
    finaltotal = subtotal+tax
    print(
        f"Sub Total : {subtotal} | Tax : {tax} | Final Total : {finaltotal} \n\n")
except Exception as ex:
    print(ex)

# Task2
orders = [1200, 2500, 800, 1750, 3000]
total_revenue = 0
no_discount_count = 0
for order in orders:
    if order >= 2000:
        discount = 0.15
    elif order >= 1500 and order < 2000:
        discount = 0.10
    elif order >= 1000 and order < 1500:
        discount = 0.07
    else:
        discount = 0
        no_discount_count = no_discount_count + 1
    final_order = order*(1-discount)
    total_revenue = total_revenue + final_order
    print(
        f"Order Amount : {order} | Discount : {discount}% | Final Amount {final_order} \n")

print(f"Final Revenue : {total_revenue}\n")
print("Number of Order that recieved discount : ", len(orders)-1)

# Task3
orders = []
while True:
    user_action = input(
        "Press 1 : To Add order amount.\nPress 2 : To show orders and Total. \nPress q : To Quit\nENTER THE CHOICE : ")
    if user_action == 'q' or user_action == 'Q':
        print("Exiting the program.")
        break
    elif user_action == '1':
        try:
            order_amt = int(
                input("Enter the order amount (Integer Value): "))
            orders.append(order_amt)
            print(f"Order of Rs{order_amt} Added Successfully")
        except Exception as ex:
            print(ex, "\nEnter the valid input.")
            continue
    elif user_action == '2':
        total_revenue = 0
        no_discount_count = 0
        for order in orders:
            if order >= 2000:
                discount = 0.15
            elif order >= 1500 and order < 2000:
                discount = 0.10
            elif order >= 1000 and order < 1500:
                discount = 0.07
            else:
                discount = 0
            final_order = order*(1-discount)
            total_revenue = total_revenue + final_order
            print(
                f"Order Amount : {order} | Discount : {discount}% | Final Amount {final_order} \n")
        print(f"Final Revenue : {total_revenue}\n")


# Task 4
daily = [200, 150, 0, 400, 50, -1, 300]
total_sales = 0
for sales in daily:
    if sales == -1:
        break
    elif sales == 0:
        continue
    else:
        total_sales = total_sales + sales
        print(f"Sales : {sales} and Running Total Sales : {total_sales}")
print(f"Final Total : {total_sales}")
