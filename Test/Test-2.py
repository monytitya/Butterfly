name = input("Enter your name:")
age = int(input("Enter your age:"))
gender = input("Enter your gender (M/F):")

if gender == "M" or gender == "m":     
    print("Hello Mrr.",name)
elif gender == "M" or gender == "m":
    print("Hello boy.",name)
else:
    print("Incalid gender")
         
if age >= 18:
    if gender == "M" or gender == "m":
        print("You are man and you can vote")
    elif gender == "F" or gender == "f":
        print("You are woman and you can vote")
    else:
        print("Incalid gender")
else:
    if gender == "M" or gender == "m":
        print("You are young and you cannot vote")
    elif gender == "F" or gender == "f":
        print("You are young and you cannot vote")
    else:
        print("Incalid gender")   