# Writing Effective Functions


args = ["cat", "dog", "moose"]
print(args)
print(*args)
print("cat", "dog", "moose", sep="-")
kwargsForPrint = {"sep": "-"}
print(kwargsForPrint)
print("cat", "dog", "moose", **kwargsForPrint)

print(f"kwargs = {kwargsForPrint}")

# pp. 174
def callTwice(func,*args, **kwargs):
	func(*args, **kwargs)
	func(*args, **kwargs)

callTwice(print,"cat", "dog", "moose", sep="-")

# Lambda Functions
def rectanglePerimiter(rect):
	return rect[0]*2 + rect[1] *2

myRectangle = [4,10]
print(rectanglePerimiter(myRectangle))
rectanglePerimiter = lambda rect: (rect[0]*2 + rect[1]*2)
print(rectanglePerimiter(myRectangle))

# sorts on lambda function return value
rects = [[10,2],[3,6],[2,4],[3,9],[10,7],[9,9]]
print(sorted(rects, key=lambda r: r[0]*2 + r[1]*2))
print(sorted(rects, key=lambda r: r[0]*2 + r[1]*2, reverse=True))

# new list that has strings instead of integers
mapObj = map(lambda x: str(x), [1,'2',3,4,5])
print(list(mapObj))

# Filter out odd integers
filterObj = filter(lambda x: x%2 == 0, [1,2,3,4,5,12,16,17])
print(list(filterObj))

# List comprehension
print([str(x) for x in [1,2,3,4,5,12,16,17]])

# Filter out odd integers
print([n for n in [1,2,3,4,5,12,16,17,100] if n%2 == 0])

print(f"The meaning of the universe and everything is {hex(42)} in hex, {bin(42)} in binary and {oct(42)} in octal!")

# pp. 179
print('Letters after b in "Albert": ', 'Albert'['Albert'.find('b') + 1:])
print('Letters after b in "Albert": ', 'Albert'['Albert'.find('x') + 1:])



