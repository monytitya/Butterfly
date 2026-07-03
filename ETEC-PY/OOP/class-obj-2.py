#(OOP Object-Oriented Programming) class & object
class Student:
    def __init__(self):
        self.name = ""
        self.age = 0
        self.gender = ""

    def inputStudent(self):
        self.name = input("Enter name:")
        self.age = input("Enter age:")
        self.gender = input("Enter gender:")

    def outputStudent(self):
        print("Hello Mrr.",self.name)
        print("Your age is :",self.age)
        print("Hello your gender is :",self.gender)

# Create object
s1 = Student()
s1.inputStudent()
s1.outputStudent()



