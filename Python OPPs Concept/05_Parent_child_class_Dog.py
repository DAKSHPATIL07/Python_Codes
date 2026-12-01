# Create Animal as parent class and Dog as child class using inheritance.

class Animal:     #parent class

    def __init__(self, name, legs):
        self.name = name
        self.legs = legs

    def show(self):
        print("Animal Name:", self.name)
        print("Number of Legs:", self.legs)


class Dog(Animal): #child class

    def display(self):
        print("Dog Breed:", "Labrador")
        print("Sound:", "Barks")


# Create object
d1 = Dog("Tommy", 4)

d1.show()
d1.display()


