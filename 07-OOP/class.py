

class Plane:
    def __init__(self, num_engines):
        self.num_engines = num_engines
        self.engines_active = False

    def start_engines(self):
        print("starting engines…")
        self.engines_active = True

    

    # The __str__ method is a special method that defines how the object should be represented as a string. When you print an object, Python calls the __str__ method to get its string representation.
    def __str__(self):
        status = "active" if self.engines_active else "inactive"
        return f"Plane with {self.num_engines} engines. Engines are {status}."

    # Alternatively, you can use a lambda function to define the __str__ method in a more concise way, but it may be less readable for complex logic. Its advised to avoid short lambda functions for complex logic as it can make the code harder to read and maintain.
    # __str__ = lambda self: f"Plane with {self.num_engines} engines, active: {self.engines_active}"


my_plane = Plane(2) # my_plane is an object (instance) of the Plane class. We can create multiple planes with different number of engines and they will all have the same methods and properties defined in the Plane class.

print(Plane.__name__) # Plane

print(my_plane.num_engines)      # 2
print(my_plane.engines_active)   # False

print(my_plane) # Plane with 2 engines, active: False

my_plane.start_engines()

print(my_plane.engines_active)   # True