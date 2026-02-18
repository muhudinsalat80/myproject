class Person:
    def __init__(self, name):
        self.name = name

    def greet(self):
        print(f"Hello, my name is {self.name}")

class Student(Person):
    pass

s = Student("Ali")
s.greet()