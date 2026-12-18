# Chapter 13 pp. 126

a, b = 42, 101
print(a, b)

# A series of ^ or operation will end up swapping their values
a = a ^ b
print(a)
b = a ^ b
print(b)
a = a ^ b
print(a, b)

import timeit

print(timeit.timeit("a,b = 42,101; a = a ^ b;b = a ^ b;a = a ^ b; ", number=1000) * 60)

print(timeit.timeit("a,b = 42,101; temp = a; a = b;b = temp", number=1000) * 60)

print(timeit.timeit("a,b = 42,101; a,b = b,a", number=1000) * 60)
