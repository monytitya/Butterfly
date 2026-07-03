#Condition statement
price = 100
if price > 50:
    print("Price is greater than 50")


#control statement has 3 if statement if-elif-else
name = input ("Please enter your name:")
score = int(input("Please enter your score:")) # use if work for only condition is true

print("Hello",name)
if score >= 90:
    print("PASS A")
elif score >= 80:  #use elif work for true and false statement
    print("PASS B")
elif score >= 70:
    print("PASS C")
elif score >= 60:
    print("PASS D")
else:
    print("FAIL F")

age = 18
if age >= 18:
    print("You can vote")
else:
    print("You cannot vote")