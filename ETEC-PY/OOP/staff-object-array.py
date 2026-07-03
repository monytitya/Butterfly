class staff:
    def __init__(self):
        self.name = ""
        self.gender = ""
        self.age = 0
        self.salary = 0
        self.work_day = 0
        self.bonus = 0

    def inputstaff(self):
        self.name = input("Enter name:")
        self.gender = input("Enter gender:")
        self.age = int(input("Enter age:"))
        self.salary = float(input("Enter salary:"))
        self.work_day = int(input("Enter work_day: "))

        #Calculate bonus
        if self.work_day > 26:
            self.bonus = self.salary * 0.1
        else:
            self.bonus = 0

    def outputstaff(self):
        print("======== Staff info =======")
        print("Your name is:",self.name)
        print("Your gender is:",self.gender)
        print("Your age is:",self.age)
        print("Your salary is:",self.salary)
        print("Your work_day is:",self.work_day)
        print("Your Bonus is:",self.bonus)
        print("Total Salary:",self.salary + self.bonus)

# Array of objects
staff_list = []

n = int(input("How many staff? "))

for i in range(n):
    s = staff()
    s.inputstaff()
    staff_list.append(s)

# Display all staff
for s in staff_list:
    s.outputstaff()
    
