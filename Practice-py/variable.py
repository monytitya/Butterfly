name = "vichea"
age = 22
height = 1.70
is_student = True
name_major = "Python Programming"
m = int(input("Enter your point of mid term:"))
f = int(input("Enter your point of final:"))

print("Hello Mrr.",name,"Your age is:",age,"Your height is:",height,"You are student",is_student)
print("Your major is:", name_major)
print("Point of First semester ETEC:",m + f)
if m + f >= 10:
    print("You Pass A")
elif m + f >= 9:
    print("You Pass B")
elif m + f >= 8:
    print("You Pass C")
elif m + f >= 7:
    print("You Pass D")
elif m + f >= 6:
    print("You Pass E")
else:
    print("You Fail F")