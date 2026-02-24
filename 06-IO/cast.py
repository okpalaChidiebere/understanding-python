
age = int(input("Enter your age: ")) # input returns a string, so we need to convert it to an integer using int()
print("You are", age, "years old")

price = input("Enter price: ")
price = float(price)   # Convert string to float
print(price)
print(f"${price:.2f}") # format price to 2 decimal places
print(type(price)) # <class 'float'>