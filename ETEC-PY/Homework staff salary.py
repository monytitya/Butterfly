# Input data
name = input("Enter your name:") 
position = input("Enter your position:")
salary = float(input("Enter your salary:"))
work_days = int(input("Enter your work days:"))
# bonus = float(input("Enter your bonus:"))
# bonus = salary * work_days > 28
if work_days > 28:
    bonus = salary / 10    #*0.1  bonus = 10% of salary
else:
    bonus = 0

# if work_days > 28:
#     overtime_days = work_days - 28
#     bonus = (salary / 28) * overtime_days
# else:
#     bonus = 0

# total_salary = salary + bonus

# Calculate total salary
total_salary = (salary / 28) * work_days + bonus

# output

print("\n--- Salary Information ---")
print("name:",name)
print("position:", position)
print("Base salary:", salary, "$")
print("work days:", work_days)
print("Bonus:", bonus)
print("Total Salary:", total_salary)