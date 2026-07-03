#object array
class staff :
    def __init__(self):
        self.name = "" 
        self.gender = ""
        self.age = 0

    def inputstaff(self):
        self.name = input("Enter name:")
        self.gender = input("Enter gender:")
        self.age = input("Enter age:")

    def outputstaff(self):
        print("==========Staff info===========")
        print("Hello :",self.name)
        print("Your gender is:",self.gender)
        print("Your age is:",self.age)

# Create array (list) of object
staff_list = []

n = int(input("How many staff?:"))

for i in range(n):
    s = staff()
    s.inputstaff()
    staff_list.append(s)

#Display all staff
for s in staff_list:
    s.outputstaff()