class Student:
    def __init__(self):
        self.__age = 18

    def get_age(self):
        return self.__age

    def set_age(self, age):
        self.__age = age

s = Student()
s.set_age(20)
print("Age:", s.get_age())