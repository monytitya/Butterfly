#user define function
#non return function
#-non return function with no parameter

def number(a):
    print(a)
    a = int(input("Enter a:"))
    # number(a)
# number(5)


def rectangle(length, width):
    result = length * width
    print("The area of rectangle is:", result)

l = float(input("input length:"))
w = float(input("input width:"))
rectangle(l,w)
