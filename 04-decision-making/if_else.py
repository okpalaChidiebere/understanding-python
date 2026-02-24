# In Python, decision-making uses:

# if

# elif (not elseif)

# else

# Note: Python uses indentation (usually 4 spaces). So it matters

# Basic if
age = 18
if age >= 18:
    print("You are an adult")

# if + else
age = 16
if age >= 18:
    print("You are an adult")
else:
    print("You are a minor")

# if + elif + else
score = 85
if score >= 90:
    print("Grade: A")
elif score >= 80:
    print("Grade: B")
elif score >= 70:
    print("Grade: C")
else:
    print("Grade: F")


# Nested Example
age = 20
has_id = True
if age >= 18:
    if has_id:
        print("You may enter")
    else:
        print("Bring ID")
else:
    print("Too young")

# One-Line (Ternary) example
age = 20
status = "Adult" if age >= 18 else "Minor"
print(status) # Adult
