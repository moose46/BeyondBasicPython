"""
Beyond Basic Stuff with Python
Chapter 6

"""

# from __future__ import braces  # noqa: F401
import this  # noqa: F401

# Use enumerated instead of range()
animals = ["cat", "dog", "monkey", "elephant", "giraffe"]
for i in range(len(animals)):
    print(f"i: {i}, animal: {animals[i]}")

# pythonic example
animals = ["cat", "dog", "monkey", "elephant", "giraffe"]
for i, animal in enumerate(animals):
    print(f"i: {i}, animal: {animal}")

# use with statement to open files
# unpythonic example
f = open("myfile.txt", "w")  # noqa: SIM115
f.write("Hello World")
f.close()

try:
    f = open("myfile.txt", "w")  # noqa: SIM115
    eggs = 42 / 0
    f.close()
except:  # noqa: E722
    print("Some error occurred!")
# pythonic example
with open("myfile.txt", "w") as f:
    f.write("Hello World")


# Use is to check for None, not equality
# unpythonic example pp.94
class SomeClass:
    def __eq__(self, other):
        if other is None:
            return True


spam = SomeClass()
print(spam == None)  # True, but not pythonic
print(spam is None)  # False, but pythonic

print("Hello, World!"[7:12])
print("Hello, World!"[:5])
print(["cat", "dog", "monkey", "elephant", "giraffe"][2:])

# unpythonic example Shallow Copies of lists pp. 97
spam = ["cat", "dog", "monkey", "elephant", "giraffe"]
eggs = spam[:]
print(f"eggs: {eggs}")
print(f"id(eggs): {id(eggs)}")
print(f"id(spam): {id(spam)}")
print(f"Are they the same object? {id(eggs) == id(spam)}")  # False, different objects

# Pythonic example pp. 97
spam = ["cat", "dog", "monkey", "elephant", "giraffe"]
eggs = spam.copy()
print(f"eggs: {eggs}")
print(f"id(eggs): {id(eggs)} id(spam): {id(spam)}")
print(f"Are they the same object? {id(eggs) == id(spam)}")  # False, different objects

# Pythonic Ways to use Disctionaries pp. 98
# unpythonic example
numberOfPets = {"dogs": 2}
if "cats" in numberOfPets:
    print(f"Number of cats: {numberOfPets['cats']}")
else:
    print("Number of cats: 0")

# pythonic example
numberOfPets = {"dogs": 2}
print(f"Number of cats: {numberOfPets.get('cats', 0)}")

# Use collections.defaultdict to avoid KeyError pp. 99
from collections import defaultdict
scores = defaultdict(int)
scores["Alice"] += 1
print(f"Alice's score: {scores['Alice']}")
scores["Harry"]
print(f"Harry's score: {scores['Harry']}")  
scores["Harry"] += 40
print(f"Harry's score: {scores['Harry']}")  # 40


booksReeadBy = defaultdict(list)
booksReeadBy["Alice"].append("The Great Gatsby")
booksReeadBy["Alice"].append("The Catcher in the Rye")
print(f"Alice's books: {booksReeadBy['Alice']}")
print(f"Bob's books: {booksReeadBy['Bob']}")  # Bob has no books, but no KeyError


# Use Dictionaries instead of if statements pp. 100
holiday = {"New Year's Day": "January 1", "Independence Day": "July 4", "Thanksgiving": "November 24", "Christmas": "December 25"}
print(f"Independence Day is on {holiday['Independence Day']}")
print(f"Christmas is on {holiday['Christmas']}")

spam = "dog"
print(spam in ("cat", "dog", "monkey", "elephant", "giraffe"))
