class Student:
    def __init__(self):
        self._age = 18
        self.__name = "Ravi"

    def display(self):
        print(self._age)
        print(self.__name)

s = Student()
s.display()