def a():
    print("Start of a()")  # calling b() from a()
    b()


def b():
    print("start of b()")  # calling c() from b()
    c()


def c():
    print("Start of c()")  # calling d() from c()
    42 / 0  # This will raise a ZeroDivisionError


a() # call the function a() to start the chain of function calls
