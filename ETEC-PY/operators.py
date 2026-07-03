# Arimethic operators : + - * / % // **

num1 = int(input("Enter num1: "))
num2 = int(input("Enter num2: "))

print(num1,"+",num2,"=",num1 + num2)
print(num1,"-",num2,"=",num1 - num2)
print(num1,"*",num2,"=",num1 * num2)
print(num1,"/",num2,"=",num1 / num2)
print(num1,"%",num2,"=",num1 % num2)

print(num1,"//",num2,"=",num1 // num2)
print(num1,"**",num2,"=",num1 ** num2)
print(2**5) # 2*2*2*2*2 = 32


# Comparison operators : == != > < >= <=

a=20
b=20
print(a==b)  # True
print(a>b)   # False  
print(a<b)   # True 
print(a>=b)  # True 
print(a<=b)  # True
print(a!=b)  # False

# logical operators : and or not

x=10
y=20

print(x<5 and y>15)  # False
print(x<5 or y<15) # True
print(not a==10) # False