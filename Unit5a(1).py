class Student:
    name = "Ravi"
    age = 18

    def display(self):
        print(self.name, self.age)

s = Student()
print(s.name)
print(s.age)
s.display()