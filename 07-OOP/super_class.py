class Vehicle:
    def __init__(self, color='blue', wheels=4, horn='beep beep'):
        self.color = color
        self.wheels = wheels
        self.horn = horn

    def honk_horn(self):
        print(self.horn)


class Bicycle(Vehicle):
    brand = "Generic Bike"
    def __init__(self, color, wheels=2, horn='honk honk'):
        super().__init__(color, wheels, horn)

    # 🔥 Overriding the parent method
    # def honk_horn(self):
    #     super().honk_horn()      # Call parent method first
    #     print("...but it's a bicycle sound!")

car = Vehicle()
car.honk_horn()        # beep beep

bike = Bicycle("red")
bike.honk_horn()    # honk honk

print(bike.color)   # red
print(bike.wheels)  # 2
print(bike.brand)   # Generic Bike

bike.color = "green"
bike.brand = "Trek"
print(bike.brand)   # Trek
print(bike.color)   # green