#else work for false
number = int(input("Enter number:"))
if number % 2 == 0:
    print("The number is even.")
else:
    print("The number is odd.")


#use if else statement with and or 
username = input("your username:")
password = input("your password:")
if username== "admin" and password == "1234":
    print("Login success")
else:
    print("incorrect username or password")

print("Do you love me?")
answer = input("please answer the question[yes/no]:")
if answer == "no" or answer == "No":
    print("Goodbye")
else:
    print("Sure!Do you love me?")
answer = input("please answer the question[yes/no]:")
if answer == "no" or answer == "No":
    print("Goodbye")
else:
    print("I love you too!!!")