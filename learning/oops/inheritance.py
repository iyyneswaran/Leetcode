# Inheritance is a fundamental concept in object-oriented programming (OOP) that involves creating new classes (subclasses or derived classes) based on existing classes (superclasses or base classes). 

# A car is a vehicle 
# A bike is a vehicle

class Vehicle:
    def __init__(self, brand, model, year):
        self.brand = brand
        self.model = model
        self.year = year

    def start(self):
        print("Vehicle is starting")

    def stop(self):
        print("Vehicle is stopping")

# Inherit 
class Car(Vehicle):
    # adding specific methods only for car 
    def __init__(self, brand, model, year, number_of_doors, number_of_wheels):
        super().__init__(brand, model, year)
        self.number_of_doors = number_of_doors
        self.number_of_wheels = number_of_wheels

class Bike(Vehicle):
    def __init__(self, brand, model, year, bike_cc):
        super().__init__(brand, model, year)
        self.bike_cc = bike_cc

car = Car("Ford", "Focus", 2008, 5, 4)
bike = Bike("Honda", "Scoopy", 2018, 125)
print(car.__dict__)
print(bike.__dict__)

car.start()
car.stop()
bike.start()
bike.stop()