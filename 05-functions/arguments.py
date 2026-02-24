

# Basic Positional variable Arguments
def greet(name, age):
    print(f"Hello {name}, you are {age}")

greet("Alice", 25)
greet(age=25, name="Alice") # You can name them when calling the function. Order does not matter when using keywords as arguments.


# default arguments. Default parameters must come after non-default ones. so def greet(age=18, name):  will result in error
def greet(name, age=18):
    print(f"Hello {name}, you are {age}")

greet("Bob")        # uses default age
greet("Bob", 30)    # overrides default

# Variable-Length Arguments (*args)
def add_numbers(*args):
    total = 0
    for num in args:
        total += num
    return total

print(add_numbers(1, 2, 3, 4))

# Variable-Length Keyword Arguments (**kwargs)
def print_info(**kwargs):
    for key, value in kwargs.items():
        print(key, value)

print_info(name="Alice", age=25)

# Force arguments to be passed as keywords using *. Everything after * must be keyword-only.
def greet(name, *, age):
    print(name, age)

greet("Alice", age=25)  # Works
# greet("Alice", 25)    # Error


# Positional-Only Arguments (Python 3.8+). Everything before / is positional-only.
def greet(name, /, age):
    print(name, age)

greet("Alice", 25)      # Works
# greet(name="Alice", age=25)  # Error


# Mixing Argument Types (Order Matters)
# Order must be: Regular positional, Default, *args, **kwargs
def example(a, b=2, *args, **kwargs):
    pass


# Type Hints (Optional but Professional)
def greet(name: str, age: int) -> str:
    return f"{name} is {age}"

# Unpacking Arguments
def add(a, b):
    return a + b

nums = [3, 5]
print(add(*nums)) # Unpacking list/tuple

def greet(name, age):
    print(name, age)

data = {"name": "Alice", "age": 25}
greet(**data) # Unpacking dictionary


# Mutable Default Argument Trap ⚠️
# Bad: because the list persists across calls.
# def add_item(item, items=[]):
#     items.append(item)
#     return items

# Correct way:
# def add_item(item, items=None):
#     if items is None:
#         items = []
#     items.append(item)
#     return items