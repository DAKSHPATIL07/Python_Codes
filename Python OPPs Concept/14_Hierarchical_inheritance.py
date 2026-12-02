# Hierarchical Inheritance

# Parent Class
class Father:
    def show(self):
        print("This is Father")

# First Child Class
class Son(Father):
    def son(self):
        print("This is Son")

# Second Child Class
class Daughter(Father):
    def daughter(self):
        print("This is Daughter")

# Creating Son object
s = Son()
s.show()       # Calling parent class method
s.son()        # Calling child class method

# Creating Daughter object
d = Daughter()
d.show()       # Calling parent class method
d.daughter()   # Calling child class method

