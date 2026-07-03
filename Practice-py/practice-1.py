name = "S.vichea"
salary = float(input("Enter your salary:"))
work_days = int(input("Enter your work days:"))
if work_days >28:
    bonus = salary / 10
else:
    bonus = 0

total = (salary / 28) * work_days + bonus

print("your name:", name)
print("your salary", salary)
print("your work:", work_days)
print("your bonus:", bonus)
print("your total salary:", salary + bonus)