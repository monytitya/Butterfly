name = input("Please enter your name:")
major = input("Please enter your major your learn:")
score = float(input("Please enter your score:"))
if major == "Python Programming" or major == "python programming":
    print("Hello Mrr.",name,"Your major is",major,"Your score is",score)


if score >= 90:
    print("You Pass A")
elif score >= 80:
    print("You pass B")
elif score >= 70:
    print("You pass C")
elif score >= 60:
    print("You pass D")
elif score >= 50:
    print ("You pass E")
else:
    print("You fail f")

rating = 4.2

if rating >= 4.5:
    print("⭐⭐⭐⭐⭐ Excellent")
elif rating >= 3.5:
    print("⭐⭐⭐⭐ Good")
elif rating >= 2.5:
    print("⭐⭐⭐ Average")
elif rating >= 1.5:
    print("⭐⭐ Bad")
else:
    print("⭐ Very bad")

# Write code below 
user = input("Please enter your name:")
grade = int(input("Please enter your grad:"))

if grade == 9:
  print("Freshman")
elif grade == 10:
  print("Sophomore")
elif grade == 11:
  print("Junior")
elif grade == 12:
  print("Senior")
else:
  print("TBD")

username = input("Please enter your username:")
password = input("Please enter your password:")

if username == "admin" and password =="admin123":
    print("Login successfully")
else:
    print("Incorrect username or password")