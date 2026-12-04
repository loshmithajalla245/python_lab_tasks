# Multiple Inheritance
class A:
    def show(self):
        print("Class A")

class B:
    def display(self):
        print("Class B")

class C(A, B):
    pass

c = C()
c.show()
c.display()

# Multilevel Inheritance
class X:
    def one(self):
        print("Class X")

class Y(X):
    pass

class Z(Y):
    pass

z = Z()
z.one()