#Control statement
age = int(input("Please enter your age:"))

if age >= 18:
    print("You can vote")
else:
    print("You cannot vote")
#if statement work for true and else work for false! 
# if else statement work for true and false "work true on if work fale on else"
username = input("your username:")
password = input("your password:")
if username == "admin" and password == "1234":  
    print("Login success")
if username != "admin" or password != "1234":
    print("incorrect username or password")

#else work for fale and elif work for true

username = input("your username:")
password = input("your password:")
if username== "admin" and password == "1234":
    print("Login success")
else:
    print("incorrect username or password")