import math
def add(x, y): return x+y
def subtract(x, y): return x-y
def multiply(x, y): return x*y
def divide(x, y):
    if y==0:
        print("Not defined")
    else:
        return x/y
def power(x, y): return x**y
def logarithm(x, base= math.e): return math.log(x, base)
def calculator():   
    while True:
        operation=input("Enter operation, or exit to quit: ")
        if operation=="exit":
            break
        x=float(input("Enter first number:"))
        y=float(input("Enter second number:"))
        if operation=="+":
            print(add(x, y))
        elif operation=="-":
            print(subtract(x, y))
        elif operation=="*":
            print(multiply(x, y))
        elif operation=="/":
            print(divide(x, y))
        elif operation=="**":
            print(power(x, y))
        elif operation=="log":
            base=float(input("Enter base:"))
            print(logarithm(x, base))