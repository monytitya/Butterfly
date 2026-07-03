class  Teacher:
    def __init__(self):
        self.__id = 0
        self.__name = "null"
        self.__gender = "null"

    def set_student(self, id, name, gender):
        self.__id = id
        self.__name = name
        self.__gender = gender

    def get_student(self):
        print(self.__id)
        print(self.__name)
        print(self.__gender)


t = Teacher()

t.set_student(1234, "vichea", "Male")
t.get_student()