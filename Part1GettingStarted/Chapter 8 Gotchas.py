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

# references, Memory and sys.getsizeof()
import sys

print(sys.getsizeof("cat"))
print(sys.getsizeof("this is a much longer string than just the word 'cat'"))
print(sys.getsizeof(["cat"]))
print(sys.getsizeof("poop"))
a = {"poo": 2}
print(a)
a = [""]
