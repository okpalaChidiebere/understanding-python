# if (n := len("hello")) > 3:
(h := len("hello")) # Walrus Operator := (Assignment Expression). This is basically thesame as n = 5
print(h)

# Where the Walrus Operator comes in handy is when when you want to a conditional assignment logic or want cleaner code in loops
# a general idea when to use this operator is with expensive calls like loop, inputs. If the logic will be cleaner with two lines then dont use it

if (n := len("hello")) > 3:
    print(n)

# Here it:

# gets length of string

# Assigns to n

# Checks condition

# Uses n

x = 5
x += 3   # same as x = x + 3

print(x)  # 8

x = 10
x /= 2   # same as x = x / 2

print(x)  # 5.0; Note: /= always results in a float.