# Hybrid Inheritance

# First Parent Class
class Father:
    def show(self):
        print("Father")

# Second Parent Class
class Mother:
    def display(self):
        print("Mother")

# Multiple Inheritance: Son inherits Father and Mother
class Son(Father, Mother):
    def son(self):
        print("Son")

# Multilevel Inheritance: Grandson inherits Son
class Grandson(Son):
    def grandson(self):
        print("Grandson")

# Creating Grandson object
g = Grandson()

g.show()       # Calling Father method
g.display()    # Calling Mother method
g.son()        # Calling Son method
g.grandson()   # Calling Grandson method