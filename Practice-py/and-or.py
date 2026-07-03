username = input("Enter your username:")
password = input("Enter your password:")
if username == "admin" and password == "1234":
    print("Login successfully")
    if username != "admin" or password != "1234":
        print("Incorrect username or password")