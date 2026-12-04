class Demo:
    def show(self):
        print("Instance Method")

    @classmethod
    def cls(cls):
        print("Class Method")

    @staticmethod
    def stat():
        print("Static Method")

d = Demo()
d.show()
d.cls()
d.stat()