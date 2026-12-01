# Create Father, Mother and Son classes using multilevel inheritance and super().

class Father:
    def __init__(self):
        self.name = "Rahul"

    def show(self):
        print("Father:", self.name)


class Mother(Father):
    def __init__(self):
        super().__init__()
        self.mname = "Priya"

    def show(self):
        super().show()
        print("Mother:", self.mname)


class Son(Mother):
    def __init__(self):
        super().__init__()
        self.sname = "Daksh"

    def show(self):
        super().show()
        print("Son:", self.sname)


s1 = Son()
s1.show()