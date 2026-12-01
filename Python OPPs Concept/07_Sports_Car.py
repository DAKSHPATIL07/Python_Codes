# Create Vehicle as parent, Car and SportsCar as child classes using inheritance.

class Vehicle:
    def __init__(self, brand):
        self.brand = brand

class Car(Vehicle):
    def __init__(self, brand, model):
        super().__init__(brand)
        self.model = model

class SportsCar(Car):
    def __init__(self, brand, model, speed):
        super().__init__(brand, model)
        self.speed = speed

    def show(self):
        print("Brand:", self.brand)
        print("Model:", self.model)
        print("Speed:", self.speed)


s1 = SportsCar("Ferrari", "488", "330 km/h")
s1.show()

