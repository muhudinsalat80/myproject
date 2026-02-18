class Dog:
    def __init__(self, name):
        self.name = name  # Attribute (data)

    def bark(self):       # Method (behavior)
        print(f"{self.name} says Woof!")

# Create an object (instance) of the Dog class
buddy = Dog("Buddy")

# Call the bark method on the buddy object
buddy.bark()
