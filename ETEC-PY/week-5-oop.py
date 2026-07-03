#(OOP Object-Oriented Programming) 1.Encapsulatio
class Student:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def greet(self):
        print("Hello, my name is", self.name)

# Create object
s1 = Student("Dara", 20)

print(s1.name)
s1.greet()


