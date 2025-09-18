# Base class
class Vehicle:
    def __init__(self, brand, model, year, color):
        self.brand = brand
        self.model = model
        self.year = year
        self.color = color
        self.is_moving = False
    
    def move(self):
        """Base move method - should be overridden by subclasses"""
        raise NotImplementedError("Subclasses must implement move() method")
    
    def stop(self):
        """Stop the vehicle"""
        if self.is_moving:
            self.is_moving = False
            return f"{self.brand} {self.model} has stopped 🛑"
        return f"{self.brand} {self.model} is already stopped"
    
    def get_info(self):
        """Get vehicle information"""
        return f"{self.year} {self.color} {self.brand} {self.model}"
    
    def __str__(self):
        return self.get_info()

# Subclass Car
class Car(Vehicle):
    def __init__(self, brand, model, year, color, fuel_type, doors):
        super().__init__(brand, model, year, color)
        self.fuel_type = fuel_type
        self.doors = doors
        self.mileage = 0
    
    def move(self):
        """Car-specific move method"""
        self.is_moving = True
        self.mileage += 10  # Simulate adding mileage
        return f"{self.brand} {self.model} is driving on the road 🚗 (Mileage: {self.mileage} km)"
    
    def honk(self):
        """Car-specific method"""
        return "Beep beep! 🚗"
    
    def get_info(self):
        """Override get_info with car-specific details"""
        return f"{super().get_info()} - {self.doors}-door {self.fuel_type} car"

# Subclass Airplane
class Airplane(Vehicle):
    def __init__(self, brand, model, year, color, wingspan, max_altitude):
        super().__init__(brand, model, year, color)
        self.wingspan = wingspan
        self.max_altitude = max_altitude
        self.altitude = 0
    
    def move(self):
        """Airplane-specific move method"""
        self.is_moving = True
        self.altitude = min(self.altitude + 1000, self.max_altitude)
        return f"{self.brand} {self.model} is flying at {self.altitude} feet ✈️"
    
    def takeoff(self):
        """Airplane-specific method"""
        self.is_moving = True
        self.altitude = 1000
        return f"{self.brand} {self.model} is taking off! 🛫"
    
    def land(self):
        """Airplane-specific method"""
        self.is_moving = False
        self.altitude = 0
        return f"{self.brand} {self.model} has landed safely 🛬"
    
    def get_info(self):
        """Override get_info with airplane-specific details"""
        return f"{super().get_info()} - Wingspan: {self.wingspan}m, Max Altitude: {self.max_altitude}ft"

# Subclass Boat
class Boat(Vehicle):
    def __init__(self, brand, model, year, color, boat_type, max_speed):
        super().__init__(brand, model, year, color)
        self.boat_type = boat_type
        self.max_speed = max_speed
        self.current_speed = 0
    
    def move(self):
        """Boat-specific move method"""
        self.is_moving = True
        self.current_speed = min(self.current_speed + 5, self.max_speed)
        return f"{self.brand} {self.model} is sailing at {self.current_speed} knots ⛵"
    
    def anchor(self):
        """Boat-specific method"""
        self.is_moving = False
        self.current_speed = 0
        return f"{self.brand} {self.model} has dropped anchor ⚓"
    
    def get_info(self):
        """Override get_info with boat-specific details"""
        return f"{super().get_info()} - {self.boat_type} boat, Max Speed: {self.max_speed} knots"

# Demonstration function
def vehicle_demo():
    """Demonstrate polymorphism with different vehicles"""
    print("=== Vehicle Polymorphism Demo ===")
    print()
    
    # Create different vehicle objects
    vehicles = [
        Car("Toyota", "Camry", 2022, "Blue", "Hybrid", 4),
        Airplane("Boeing", "737", 2018, "White", 35.8, 41000),
        Boat("Sea Ray", "Sundancer", 2020, "White", "Yacht", 30),
        Car("Tesla", "Model S", 2023, "Red", "Electric", 4),
        Airplane("Airbus", "A320", 2019, "Blue", 35.8, 39000)
    ]
    
    # Demonstrate polymorphism - same method, different behavior
    for i, vehicle in enumerate(vehicles, 1):
        print(f"Vehicle {i}: {vehicle.get_info()}")
        print(f"Move: {vehicle.move()}")
        print(f"Move again: {vehicle.move()}")
        
        # Demonstrate class-specific methods
        if isinstance(vehicle, Car):
            print(f"Honk: {vehicle.honk()}")
        elif isinstance(vehicle, Airplane):
            print(f"Takeoff: {vehicle.takeoff()}")
        elif isinstance(vehicle, Boat):
            print(f"Anchor: {vehicle.anchor()}")
        
        print(f"Stop: {vehicle.stop()}")
        print("-" * 50)
        print()
    
    # Show encapsulation - accessing attributes
    print("=== Encapsulation Example ===")
    my_car = vehicles[0]
    print(f"Car brand (accessed): {my_car.brand}")
    print(f"Car mileage (internal state): {my_car.mileage} km")
    print("Mileage is encapsulated within the Car object!")

# Run the demonstration
if __name__ == "__main__":
    vehicle_demo()