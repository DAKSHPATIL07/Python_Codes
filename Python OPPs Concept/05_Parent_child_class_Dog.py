# Create a class Animal with attributes name and legs. Create a class Dog which inherits from Animal and has methods to display the name and number of legs of the dog.
class Animal:
    def __init__(self,name,legs):
        self.name = name
        self.legs = legs

    def getName(self):
        pass

    def getLegs(self):
        pass

class Dog(Animal):
    def getName(self):
        print("Name of Animal is:",self.name)

    def getLegs(self):
        print("Legs:",self.legs)


a1 = Dog("Dog",4)


a1.getName()
a1.getLegs()

