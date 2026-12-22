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

print(addition(3, 5), least_difference(1, 3, 7), least_difference1(1, 3, 7), sep=', ')

def subtraction(a, b):
    print(a - b)

subtraction(10, 4)

def greet(who="Colin"):
    print("Hello,", who)
    
greet() #No argument given, so the default is used
greet(who="Kaggle") #Keyword argument: you name the parameter
# (In this case, we don't need to specify the name of the argument, because it's unambiguous.)
greet("world") #Positional argument: the value goes to the first parameter

def mult_by_five(x):
    return 5 * x

def call(fn, arg):
    """Call fn on arg"""
    return fn(arg)

def squared_call(fn, arg):
    """Call fn on the result of calling fn on arg"""
    return fn(fn(arg))

print(
    call(mult_by_five, 1),
    squared_call(mult_by_five, 1), 
    sep='\n' # '\n' is the newline character - it starts a new line
)

def mod_5(x):
    """Return the remainder of x after dividing by 5"""
    return x % 5

print(
    'Which number is biggest?',
    max(100, 51, 14),
    'Which number is the biggest modulo 5?',
    max(100, 51, 14, key=mod_5),
    sep='\n',
)

orders = [
    {"id": 1, "status": "SUCCESS", "amount": 120},
    {"id": 2, "status": "FAILED", "amount": 80},
    {"id": 3, "status": "SUCCESS", "amount": 45},
    {"id": 4, "status": "FAILED", "amount": 200},
]
#1 return only the failed orders;
print([order for order in orders if order["status"] == "FAILED"])
#2 return the number of successful orders;
success = []
n=0
for order in orders:
    if order["status"] == "SUCCESS":
        success.append(order)
print(len(success))
#3 return a dictionary counting orders by status
counts = {}
for order in orders:
    status = order["status"]
    #print(status)
    counts[status] = counts.get(status, 0) + 1
print(counts)