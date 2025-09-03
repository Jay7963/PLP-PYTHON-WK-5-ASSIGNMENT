class Vehicle:
    def move(self):
        raise NotImplementedError("Subclass must implement abstract method.")

class Car(Vehicle):
    def move(self):
        print("Driving 🚗")

class Plane(Vehicle):
    def move(self):
        print("Flying ✈️")

class Boat(Vehicle):
    def move(self):
        print("Sailing ⛵")

def make_it_move(vehicle):
    vehicle.move()

my_car = Car()
my_plane = Plane()
my_boat = Boat()

print("Polymorphism:")
make_it_move(my_car)
make_it_move(my_plane)
make_it_move(my_boat)
