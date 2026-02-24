# There are 3 main logical operators:

# and — Both Must Be True

# or — At Least One Must Be True

# not — Reverses the Boolean


age = 25
has_id = True
print(age >= 18 and has_id)  
# True


is_weekend = False
is_holiday = True
print(is_weekend or is_holiday)
# True

is_logged_in = True
print(not is_logged_in)
# False


username = "admin"
password = "1234"

if username == "admin" and password == "1234":
    print("Login successful")
else:
    print("Access denied")

False and print("Hello") # Nothing prints — because and stops at False.
True or print("Hello") # Nothing prints — because or stops at True.