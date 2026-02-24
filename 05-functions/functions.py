# Structure of a Function

# def function_name(parameters):
#     # code here
#     return value  # optional

# function with with explicit return
def count_vowels(text):
    vowels = "aeiou"
    count = 0
    
    for letter in text.lower():
        if letter in vowels:
            count += 1
    
    return count

print(count_vowels("Hello World"))

def print_numbers(n):
    for i in range(1, n + 1):
        print(i)

print_numbers(5)


# recursion
def sum_all(n):
    if n == 0:
        return 0
    return n + sum_all(n-1)

print(sum_all(5))

