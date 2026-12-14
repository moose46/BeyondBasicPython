"""
Beyond the Basics of Python

In Python, a magic number most commonly refers to an unnamed numeric literal placed directly in source code without explaining what it represents. Depending on your context, it can also refer to a file format signature or a classic math coding problem.

Bad Magic Number Example:
def calculate_total(subtotal):
    return subtotal * (1 + 0.0825) + 4.99

Good Magic Number Example:

SALES_TAX_RATE = 0.0825
SHIPPING_FEE = 4.99

def calculate_total(subtotal):
    return subtotal * (1 + SALES_TAX_RATE) + SHIPPING_FEE


"""

import logging

logger = logging.getLogger(__name__)
logger.info("Foobar")
format = "%(asctime)s: %(levelname)s: %(message)s"

logging.basicConfig(format=format, level=logging.DEBUG, datefmt="%H:%M:%S")
logger.debug("Start of program")

print("Hello, World!")
logger.debug("End of program")

# lazy variable names
# pp. 76
password1 = "12345"
password2 = "12345"

# better variable names
password = "12345"
confirm_password = "12345"

# lazy variable names
x1, x2, x3 = 1, 2, 3

# better variable names
start_x1, start_x2, start_x3 = 1, 2, 3
end_x1, end_x2, end_x3 = 4, 5, 6

# classes that should just be functions or modules
import random


class Dice:
    def __init__(self, sides=6):
        self.sides = sides

    def roll(self):
        return random.randint(1, self.sides)


d = Dice()
print(f"class d.roll()\t= {d.roll()}")

# better as a function
print(f"function call\t= {random.randint(1, 6)}")

# list comprehensions
# pp. 77
# exclude multiples of 5
spam = []
for i in range(100):
    if i % 5 != 0:
        spam.append(str(i))
print(spam)

# better as a list comprehension
spam = [str(i) for i in range(100) if i % 5 != 0]
print(spam)

# dictionary comprehensions
# pp. 78
spam = {}
spam = {str(i): str(i) for i in range(100) if i % 5 != 0}
print(spam)

# better as a dictionary comprehension
spam = {}
spam = {str(i): i for i in range(100) if i % 5 != 0}
print(spam)

# nested lists, hard to read

nestedIntList = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
nestedStrList = [[str(i) for i in sublist] for sublist in nestedIntList]
print(nestedIntList)
print(nestedStrList)

# better as a nested list comprehension
nestedIntList = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
for sublist in nestedIntList:
    nestedStrList.append([str(i) for i in sublist])
print(nestedStrList)

# easier to read as a nested list comprehension
nestedIntList = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
flattenedList = []
for sublist in nestedIntList:
    for i in sublist:
        flattenedList.append(i)  # noqa: PERF402
print(flattenedList)

# empty except blocks, poor error handling
# pp. 79
try:
    x = input("Enter a number: ")
    x = int(x)
except ValueError:
    pass

# better error handling
try:
    x = input("Enter a number: ")
    x = int(x)
except ValueError:
    print("Invalid input. Please enter a valid number.")
