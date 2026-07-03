#user define function
#1. non return function
#2. -non return function with no parameter

def greet():
    print("Hello, welcome to ETEC Center")

def add():
    a = 20
    b = 30
    print(a, "+", b, "=", a + b)

def rectangle():
    length = float(input("input length:"))
    width = float(input("input width:"))
    result = length * width
    print("The area of rectangle is:", result)

def circle():
    R = float(input("input R:"))
    result = R*R*3.14
    print("The area of circle is:", result)

#Note! call function with()
# greet()
# add()
# rectangle()
circle()
                
