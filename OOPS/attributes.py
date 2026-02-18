class Car:
    wheels = 4 # Class Attribute (shared by all)
    def __init__(self, color, brand):
        self.color = color  # Instance Attribute
        self.brand = brand  # Instance Attribute
    
    def accelerate(self):     # Method (behavior)
        print(f"The {self.color} {self.brand} is accelerating.")

    def brake(self):          # Method (behavior)
        print(f"The {self.color} {self.brand} is braking.")    

# Creating two different objects
car1 = Car("Red", "Toyota")
car2 = Car("Blue", "Honda")



print(car1.color) # Output: Red
print(car2.color) # Output: Blue
print(car1.brand) # Output: Toyota
print(car2.brand) # Output: Honda
print(car1.wheels) # Output: 4
print(car2.wheels) # Output: 4

car1.accelerate() # Output: The Red Toyota is accelerating.
car2.accelerate() # Output: The Blue Honda is accelerating.

car1.brake() # Output: The Red Toyota is braking.
car2.brake() # Output: The Blue Honda is braking.