numbers = [1, 2, 3]

a, b, c = numbers

print(a)  # 1
print(b)  # 2
print(c)  # 3

numbers = [1, 2, 3, 4, 5]

first, second, *rest = numbers

print(first)  # 1
print(second) # 2
print(rest)   # [3, 4, 5]

# unpacking nested arrays
data = [1, [2, 3], 4]
a, (b, c), d = data


defaults = {'color': 'blue', 'wheels': 4}
custom = {'wheels': 2}

person = {'name': 'Alice', 'age': 25}

print(defaults['color'])  # blue

combined = {**defaults, **custom}
print(combined)  # {'color': 'blue', 'wheels': 2}