x = 5
print(x == 5)   # True
print(x == 3)   # False


print(x != 3)   # True
print(x != 5)   # False

x = 10
print(x > 5)    # True
print(x > 20)   # False

# Identity Operators `is` and `is not`
a = [1, 2]
b = a
c = [1, 2]
print(a is b)  # True  (same object)
print(a is c)  # False (different objects)


# Membership Operators in and not in
numbers = [1, 2, 3]
print(2 in numbers)      # True
print(5 in numbers)      # False
print(5 not in numbers)  # True

# Chained Comparisons (Very Pythonic)
x = 10
print(5 < x and x < 20)  # True; this is thesame as print(5 < x < 20) 