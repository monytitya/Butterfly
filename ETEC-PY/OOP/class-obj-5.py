#Inheritance Class ដែលផ្ដល់លក្ខណៈ = Parent (Base Class)
#Class ដែលទទួលលក្ខណៈ = Child (Derived Class)
#Parent class គឺជាគំរូដែលបង្កើតចេញពី Child class
class animal:
    def __init__(self):
        name = ""
        color = ""
        Type = ""
    
    def input(self):
        self.name = input("Enter name:")
        self.color = input("Enter color:")
        self.Type = input("Enter Type:")

class dog(animal):
    def __init__(self):
        weight = 0

    def inputDog(self):
        self.input()
        self.weight = float(input("Enter weight: kg"))


class cat(animal):
    def __init__(self):
        pass

d = dog()
d.inputDog()

# c = cat()
# c.input()