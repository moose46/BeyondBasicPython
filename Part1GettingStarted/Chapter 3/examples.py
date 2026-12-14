def getCatAmount():
    numCats = int(input("How many cats do you have? "))
    if numCats < 6:
        print("You need to get more cats!")
    else:
        print("You have too many cats!")


def spam(egs, bacon, ham):
    weights = [42.0, 13.37, 73.2]


class ExampleClass:
    def __init__(self, name):
        self.name = name

    def ExampleMethod(self):
        print(f"Hello, {self.name}!")

    def ExampleMethod2(self):
        print(f"Goodbye, {self.name}!")

    def ExampleMethod3(self):
        print(f"See you later, {self.name}!")


if __name__ == "__main__":
    spam = {"eggs", "bacon", "ham"}
    print(spam)  # {'eggs', 'bacon', 'ham'}
    getCatAmount()
