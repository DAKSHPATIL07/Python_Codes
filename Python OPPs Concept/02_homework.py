# Q1) Create a Dog class and display name and breed of 5 dogs.

class Dog:

    def __init__(self, name, breed):
        self.name = name
        self.breed = breed

    def showinfo(self):
        print("Dog Name:", self.name)
        print("Dog Breed:", self.breed)


d1 = Dog("Tommy", "Labrador")
d2 = Dog("Rocky", "German Shepherd")
d3 = Dog("Bruno", "Pug")
d4 = Dog("Max", "Golden Retriever")
d5 = Dog("Sheru", "Bulldog")

d1.showinfo()
print("-------------")
d2.showinfo()
print("-------------")
d3.showinfo()
print("-------------")
d4.showinfo()
print("-------------")
d5.showinfo()

# Q2) Create a Car class and display car details.
# If the year is less than 2000, print that the car should go in scrap.

class Car:

    def __init__(self, name, brand, color, year):
        self.name = name
        self.brand = brand
        self.color = color
        self.year = year

    def showinfo(self):
        print("Car Name:", self.name)
        print("Brand:", self.brand)
        print("Color:", self.color)
        print("Year:", self.year)

        if self.year < 2000:
            print(self.name, "should go in scrap.")


c1 = Car("Swift", "Maruti", "White", 1998)
c2 = Car("Thar", "Mahindra", "Black", 2022)

c1.showinfo()

print("-------------")

c2.showinfo()