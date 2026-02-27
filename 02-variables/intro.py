age = 30              # number (int)
price = 19.99         # float
name = "John"         # string
message = 'Hello world' # Strings use either single ' ' or double " " quotes.
is_logged_in = True   # boolean. In Python it's True and False (capitalized).
scores = [90, 85, 88] # Array (list in Python)
mixed = [1, "hello", True, price]
fstring = f"name = {name}, age = {age}"

empty_list = []      # empty list or empty_list = list() # alternative way to create an empty list
empty_dict = {}      # empty dictionary or empty_dict = dict() # alternative way to create an empty dictionary
empty_tuple = ()     # empty tuple or empty_tuple = tuple() # alternative way to create an empty tuple

scores.append(4) # add one item
scores.extend([5, 6]) # add multiple items; shortcut for extend is scores += [5, 6]
# scores.append([7, 8]) # append is used if you what to add an array into an array; # [1, 2, 3, [4, 5]]  ← nested list
numbers = scores + [22] # using + creates a new list

print(name, age) # print multiple values
print(type(is_logged_in)) # Check Data Type. So this will print `<class 'bool'>`
print(fstring)
print(repr(name))  # raw string. So it prints   `'john'`
print(dir(name))
print(numbers)

# there is no constant keyword in Python but by convention we use uppercase variable names to indicate that they should not be changed
PI = 3.14159
GRAVITY = 9.81
SPEED_OF_LIGHT = 299792458