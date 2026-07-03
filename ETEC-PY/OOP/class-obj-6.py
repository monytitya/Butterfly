#Polymorphism Function ឬ Method ឈ្មោះ1 ឬក៏មនុស្សម្នាក់ ប៉ុន្តែអាចធ្វើការបានច្រើនខុសគ្នាៗ
class Animal:
    def make_sound(self):
        print("Animal make a sound.")

class dog(Animal):
    def make_sound(self):
        print("Dog: woof Woof🐶!!!.")

class cat(Animal):
    def make_sound(self):
        print("Cat: meow meow🐈!!!.")

a = Animal()
d = dog()
c = cat()

a.make_sound()
d.make_sound()
c.make_sound()