def addition(a, b):
    return a + b

def least_difference(a, b, c):
    diff1 = abs(a - b)
    diff2 = abs(a - c)
    diff3 = abs(b - c)
    return min(diff1, diff2, diff3)

def least_difference1(a, b, c):
    diff1 = abs(a - b)
    diff2 = abs(a - c)
    diff3 = abs(b - c)
    min(diff1, diff2, diff3)

print(addition(3, 5))
print(least_difference(1, 3, 7))
print(least_difference1(1, 3, 7))

def subtraction(a, b):
    print(a - b)

subtraction(10, 4)

def greet(who="Colin"):
    print("Hello,", who)
    
greet() #No argument given, so the default is used
greet(who="Kaggle") #Keyword argument: you name the parameter
# (In this case, we don't need to specify the name of the argument, because it's unambiguous.)
greet("world") #Positional argument: the value goes to the first parameter