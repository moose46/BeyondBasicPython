def spam(message: str = "1.spam spam spam") -> None:
    print(f"{message}")


spam()
eggs = spam
eggs()


def callTwice(func):
    func("2.spam spam spam")
    func("3.spam spam spam")


callTwice(spam)

# Variable vs. Attribute pp. 124
import datetime

spam = datetime.datetime.now()
print(f"spam: {spam} {spam.year}")


# Function vs. Method pp. 124
print(f"len('Hello World') = {len('hello World')}")  # function
print(f"str.upper Hello World = {'hello World'.upper()}")  # method

# Iterable vs. Iterator pp. 125
for i in range(5):
    print(f"i: {i}")

for x in ["cat", "dog", "monkey", "elephant", "giraffe"]:
    print(f"x: {x}")

iterableObj = range(3)
print(f"iterableObj: {iterableObj}")
iteratorObj = iter(iterableObj)
print(f"iteratorObj: {iteratorObj}")
print(f"next(iteratorObj): {next(iteratorObj)}")
print(f"next(iteratorObj): {next(iteratorObj)}")
print(f"next(iteratorObj): {next(iteratorObj)}")

iterableObj = list("cat")
print(f"iterableObj: {iterableObj}")
iteratorObj1 = iter(iterableObj)
iteratorObj2 = iter(iterableObj)
print(f"iteratorObj1: {iteratorObj1}")
print(f"iteratorObj2: {iteratorObj2}")
print(f"next(iteratorObj1): {next(iteratorObj1)}")
print(f"next(iteratorObj1): {next(iteratorObj1)}")
print(f"next(iteratorObj2): {next(iteratorObj2)}")

# Syntax vs. Runtime vs. Semantic Errors pp. 126
# Syntax Error
# print("Hello World"  # missing closing parenthesis

# Semantic Error
print(f"The sum of 4 and 2 is {'4' + '2'} Semantic Error")  # incorrect
print(f"The sum of 4 and 2 is {4 + 2} Correct")  # correct


# Parameters vs. Arguments pp. 128
def greeting(name: str, species: str = "dog") -> None:  # Parameters
    print(f"{name} is a {species}!")


greeting("Fluffy", "cat")  # arguments
greeting("Fido")  # arguments, species defaults to "dog"

# bytecode vs. source code pp. 129
# https://youtu.be/mxjv9Kqzwil
# https://docs.python.org/3/glossary.html

