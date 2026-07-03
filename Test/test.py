name = input("Enter your name:")
age = int(input("Enter your age:"))
score = float(input("Enter your score:"))

print(name)
if age >= 18:
    print("You can vote")
else :
    print("You cannot vote")

if score >= 90:
    print("You Pass A")
elif score >= 80:
    print("You Pass B")
else:
    print("You files")