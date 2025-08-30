class Vehicle:
    def move(self):
        return "The vehicle is moving."

class Car(Vehicle):
    def move(self):
        return "Driving "

class Plane(Vehicle):
    def move(self):
        return "Flying "

class Boat(Vehicle):
    def move(self):
        return "Sailing"

# Test function demonstrating polymorphism
def travel(vehicle):
    print(vehicle.move())

# Create objects
my_car = Car()
my_plane = Plane()
my_boat = Boat()

# Call the same function with different object types
travel(my_car)    # Driving 
travel(my_plane)  # Flying 
travel(my_boat)   # Sailing 
