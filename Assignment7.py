# Task 1
from abc import ABC, abstractmethod


class Product:
    def __init__(self, name, price, category):
        self.name = name
        self.__price = price
        self.category = category

    def get_info(self):
        print(
            f"Product Name : {self.name}, Product Price : {self.__price}, Product Category : {self.category}")

    def apply_discount(self, percent):
        return self.__price*(1-percent/100)

    def get_price(self):
        return self.__price

    def set_price(self, new_price):
        if new_price > 0:
            self.__price = new_price

    def __str__(self):
        return f"Product : {self.name}, Price : {self.__price}, Category : {self.category}"

    def __add__(self, other):
        return Product(self.name + " & "+other.name,
                       self.__price + other.__price,
                       self.category+" & "+other.category)


class ElectronicProduct(Product):
    def __init__(self, name, price, category, warranty_years):
        super().__init__(name, price, category)
        self.warranty_years = warranty_years

    def get_info(self):
        print(
            f"Product Name : {self.name} \nProduct Price : {self._Product__price} \nProduct Category : {self.category} \nWarranty Year : {self.warranty_years}")


class Laptop(Product):
    def __init__(self, name, price, category, warranty_years, specification):
        super().__init__(name, price, category)
        self.warranty_years = warranty_years
        self.specification = specification

    def get_info(self):
        print(
            f"Product Name : {self.name} \nProduct Price : {self._Product__price} \nProduct Category : {self.category} \nWarranty Year : {self.warranty_years} \nSpecification : {self.specification}")


class Mobile(Product):
    def __init__(self, name, price, category, warranty_years, specification, os_ver):
        super().__init__(name, price, category)
        self.warranty_years = warranty_years
        self.specification = specification
        self.os_ver = os_ver

    def get_info(self):
        print(
            f"Product Name : {self.name} \nProduct Price : {self._Product__price} \nProduct Category : {self.category} \nWarranty Year : {self.warranty_years} \nSpecification : {self.specification} \nOS : {self.os_ver}")


# Task1
shoes = Product("Campus", 2000, "Shoes")
shoes.get_info()
print("Discounted Price : ", shoes.apply_discount(10))
# task2
print("Old Price : ", shoes.get_price())
shoes.set_price(2500)
print("New Price : ", shoes.get_price())
# Task3
tablet = ElectronicProduct("Samsung", 50000, "Tablet", 1)
tablet.get_info()
# Task4
dell_laptop = Laptop("Dell", 70000, "Electronics",
                     2, "16GB,256GB,intel core 5")
dell_laptop.get_info()
samsung_mob = Mobile("Samsung", 55000, "Electronics", 2,
                     "16GB,128GB,150MP", "Android 16")
samsung_mob.get_info()

# Task5


class Payment(ABC):
    @abstractmethod
    def process_payment(self, amount):
        pass


class CreditCardPayment(Payment):
    def process_payment(self, amount):
        print(f"The credit card payment amount : {amount}")


class UPIPayment(Payment):
    def process_payment(self, amount):
        print(f"The upi payment amount : {amount}")


cc_pay = CreditCardPayment()
upi_pay = UPIPayment()
cc_pay.process_payment(2000)
upi_pay.process_payment(1500)

# Task6
wallet = Product("Woodland Wallet", 1500, "Wallet")
shoes_and_wallet = shoes + wallet
print(shoes_and_wallet)

# Task 7


class Inventory:
    def __init__(self):
        self.products = []

    def add_product(self, product):
        self.products.append(product)

    def remove_product(self, product):
        self.products.remove(product)

    def get_total_value(self):
        total_val = 0
        if len(self.products) > 0:
            for product in self.products:
                total_val += product.get_price()
        return total_val

    def show_all_products(self):
        if len(self.products) > 0:
            for product in self.products:
                product.get_info()


class Store:
    def __init__(self, store_name, inventory):
        self.store_name = store_name
        self.inventory = inventory

    def add_new_product(self):
        product_name = input("Enter the name of product : ")
        product_price = float(input("Enter the product price : "))
        product_category = input("Enter the product category : ")
        product = Product(product_name, product_price, product_category)
        self.inventory.add_product(product)

    def show_summary(self):
        print(f"Store : {self.store_name}")
        self.inventory.show_all_products()
        print("Total Value : ", self.inventory.get_total_value())


my_inventory = Inventory()
my_store = Store("Tutedude", my_inventory)
for i in range(0, 3):
    my_store.add_new_product()
my_store.show_summary()
