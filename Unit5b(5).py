class Demo:
    def __init__(self, x):
        self.x = x

    def __add__(self, obj):
        return self.x + obj.x

a = Demo(10)
b = Demo(20)

print("Sum:", a + b)