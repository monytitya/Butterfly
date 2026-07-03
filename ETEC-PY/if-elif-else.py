#control statement has 3 if statement if-elif-else
name = input ("Please enter your name:")
score = float(input("Please enter your score:")) 

print("Hello Mrr.",name)
print("Your score is:",score)
if score >= 90:
    print("PASS A")
elif score >= 80:  
    print("PASS B")
elif score >= 70:
    print("PASS C")
elif score >= 60:
    print("PASS D")
elif score >= 50:
    print("PASS E")
else:
    print("FAIL F")

#
num1 = int(input("Enter num1:"))
num2 = int(input("Enter num2:"))
operator = input("Enter operator:[+ - * /]:")
if operator=="+":
    print(num1,"+",num2,"=",num1 + num2)
elif operator=="-":
    print(num1,"-",num2,"=",num1 - num2)
elif operator=="*":
    print(num1,"*",num2,"=",num1 * num2)
elif operator=="/":
    print(num1,"/",num2,"=",num1 / num2)
else:
    print("Invalid operator")