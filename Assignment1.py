# Task1
products = ["Kashmir Willow Bat", "Kookaburra Ball", "Patagonia Jacket", "Bata Shoes",
            "Peter England T-Shirt", "Park Avenue Belt", "Apple Iphone", "Dell Laptop"]
sample_product = ("Dell", 55000, "Laptop")
print(products[1])
print(products[7])
products.append("Apple watch")
products.append("Boat Headphones")
print(products)
sample_product_list = list(sample_product)
sample_product_list[1] = 60000
sample_product = tuple(sample_product_list)
print(sample_product)

# Task2
categories_set = {"Bat", "Ball", "Jacket", "Shoes",
                  "T-Shirt", "Belt", "Smart Phone", "Laptop"}
categories_set.add("Shirts")
categories_set.add("Belt")  # Ignored as repeated again
print("Laptop" in categories_set)

# Task3
price_dict = {"Kashmir Willow Bat": 2000.00, "Kookaburra Ball": 300.00, "Patagonia Jacket": 3000.00, "Bata Shoes": 3500.00,
              "Peter England T-Shirt": 2500.00, "Park Avenue Belt": 700.00, "Apple Iphone": 100000.00, "LG Referigrator": 40000.00}
price_dict["Dell Laptop"] = 80000.00
price_dict["Apple Iphone"] = 120000.00
if "LG Referigrator" in price_dict:
    del price_dict["LG Referigrator"]
total_price = sum(price_dict.values())
print(total_price)
print("Max. Price : ", max(price_dict.values()),
      "; Min. Price : ", min(price_dict.values()))

# Task4
catagory_dict = {"Kashmir Willow Bat": "Sports", "Kookaburra Ball": "Sports", "Patagonia Jacket": "Cloths", "Bata Shoes": "Cloths",
                 "Peter England T-Shirt": "Cloths", "Park Avenue Belt": "Cloths", "Apple Iphone": "Electronics", "LG Referigrator": "Electronics"}
catalog = list(
    map(lambda x: (x, price_dict[x], catagory_dict[x]) if x in price_dict and x in catagory_dict else 0, products))
catalog = list(filter(lambda x: x != 0, catalog))
category_to_product = dict()
for x in catalog:
    if x[2] in category_to_product:
        category_to_product[x[2]].append(x[0])
    else:
        category_to_product[x[2]] = [x[0]]
category_product_count = dict()
for category, products in category_to_product.items():
    category_product_count[category] = len(products)
print("Max Product Category : ", max(
    category_product_count, key=category_product_count.get))
