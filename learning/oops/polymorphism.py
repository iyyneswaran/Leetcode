# Polymorphism - Having mulitiple forms
class Vehicle:
    def __init__(self, brand, model, year):
        self.brand = brand
        self.model = model
        self.year = year

    def start(self):
        print("Vehicle is starting")

    def stop(self):
        print("Vehicle is stopping")

class Car(Vehicle):
    def __init__(self, brand, model, year, number_of_doors):
        super().__init__(brand, model, year)
        self.number_of_doors = number_of_doors


class MotorCycle(Vehicle):
    def __init__(self, brand, model, year):
            super().__init__(brand, model, year)

# Create list of vehicles to inspect
vehicles: list[Vehicle] = [
    Car("Ford", "Focus", 2008, 5),
    MotorCycle("Honda", "Scoopy", 2018)
]

for vehicle in vehicles:
    print(f"Inspecting {vehicle.brand} {vehicle.model} ({type: (vehicle).__name__})")
    vehicle.start()
    vehicle.stop()
    # if isinstance(vehicle, Vehicle):
    #     print(f"Inspecting {vehicle.brand} {vehicle.model} ({type: (vehicle).__name__})")
    #     vehicle.start()
    #     vehicle.stop()
    # else:
    #     raise Exception("Object is not a valid vehicle")      

# loop through list of vehicles and inspect them
# for vehicle in vehicles:
#     if isinstance(vehicle, Car):
#         print(f"Inspecting {vehicle.brand} {vehicle.model} ({type: (vehicle).__name__})")
#         vehicle.start
#         vehicle.stop
#     elif isinstance(vehicle, MotorCycle):
#         print(f"Inspecting {vehicle.brand} {vehicle.model} ({type: (vehicle).__name__})")
#         vehicle.start_bike
#         vehicle.stop_bike
#     else:
#         raise Exception("Object is not a valid vehicle")

