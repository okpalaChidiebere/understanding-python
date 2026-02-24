# Using *args to accept variable-length positional arguments. The arguments are stored as a tuple.
def average(*nums):
    if not nums:
        return 0  # Handle case when no numbers are passed
    total = sum(nums)
    count = len(nums)
    return total / count

print(average(1, 2, 3))  # Output: 2.0
print(average())           # Output: 0


# Using **kwargs to accept variable-length keyword arguments. The arguments are stored as a dictionary
def print_info(**kwargs):
    for key, value in kwargs.items():
        print(f"{key}: {value}")

print_info(name="Alice", age=25, city="Paris")


# 🔑 Rule: *args must come before **kwargs in the function definition.
def describe(*args, **kwargs):
    print("Positional:", args)
    print("Keyword:", kwargs)

describe(1, 2, 3, name="Bob", hobby="Cycling", age=30)
