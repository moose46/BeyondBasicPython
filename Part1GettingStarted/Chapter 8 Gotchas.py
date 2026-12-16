clothes = ["skirt", "red sock"]

"""
for clothing in clothes: # iterate over list
    if "sock" in clothing:  # find strings with 'sock'
        clothes.append(clothing)
        print(f"Added a {clothing}")
"""

clothes = ["skirt", "red sock", "blue sock"]

newClothes = []

# https://autbor.com/addingloopfixed
# adding items to a list
for clothing in clothes:
    if "sock" in clothing:
        print(f"Appending {clothing}")
        newClothes.append(clothing)
print(newClothes)
clothes.extend(newClothes)
print(f"{clothes}")

# deleting items from a list
greetings = ["hello", "hello", "mello", "yello", "hello"]

newGreetings = []

for word in greetings:
    if word in greetings and word == "hello":
        newGreetings.append(word)

greetings = newGreetings
print(f"{greetings}")

# references, Memory and sys.getsizeof() pp.138
import sys

print(sys.getsizeof("cat"))
print(sys.getsizeof("this is a much longer string than just the word 'cat'"))

numbers = ["1", "2", "3", "4", "5", "6", "7", "8", "9"]
print(numbers)
for i, number in enumerate(numbers):
    numbers[i] = int(number)
print(numbers)

spam = ["cat", "dog", "eel"]
cheese = spam
print(cheese)
print(spam)
spam[2] = "MOOSE"
print(spam)
print(cheese)
print(f"spam={id(spam)} cheese={id(cheese)}")

import copy
bacon = [2,4,8,16]
ham = copy.copy(bacon)
print(f"ham={id(ham)} bacon={id(bacon)}")
