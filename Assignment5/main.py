# Task 1
from shop_package.billing import calculate_total
import shop_package.discount as disc
import string_utils
from math_utils import square
import math_utils

a = 3
b = 2
print(a, "+", b, "=", math_utils.add(a, b))
print(a, "-", b, "=", math_utils.substract(a, b))
print(a, "^2=", square(a))

print("Square of 25 = ", square(25))

# Task 2
myTxt = "Hello World"
print("The capitalize text of ", myTxt, " : ",
      string_utils.capitalize_words(myTxt))
print("word count in ", myTxt, " : ", string_utils.word_count(myTxt))
print("Reverse String of ", myTxt, " : ", string_utils.reverse_string(myTxt))

# Task 3
print(disc.apply_discount(1000, 10))
print(disc.flat_discount(1000))
print(calculate_total([100, 200, 300]))
