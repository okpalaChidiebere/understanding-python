# Local Scope (Inside a Function)
def my_function():
    x = 10  # local variable
    print(x)

my_function()
# print(x)  ❌ Error (x doesn't exist outside)


# Global Scope
x = 10  # global variable

def my_function():
    print(x)

my_function()

# Modifying a Global Variable
def change():
    global x # use global to modify x
    x = 20

change()
print(x)  # 20

# Modifying Enclosing Variable
def outer():
    x = 10 # this is an enclosing variable

    def inner():
        nonlocal x
        x = 20

    inner()
    print(x)

outer()
