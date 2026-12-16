# Writing Effective Functions


args = ["cat", "dog", "moose"]
print(args)
print(*args)
print("cat", "dog", "moose", sep="-")
kwargsForPrint = {"sep": "-"}
print(kwargsForPrint)
print("cat", "dog", "moose", **kwargsForPrint)

print(f"kwargs = {kwargsForPrint}")
print(**kwargsForPrint)
