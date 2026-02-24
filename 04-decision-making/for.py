# for → used when you know what you’re looping over


# prints 1 to 5
for i in range(1, 6):
    print(i)


# Looping Through a String
for letter in "hello":
    if letter == "l":
        print("Found an L")


# for with else; The else runs only if the loop finishes without hitting break.
scores = [95, 82, 67, 50]
for score in scores:
    if score >= 90:
        print(score, "Grade A")
    elif score >= 80:
        print(score, "Grade B")
    elif score >= 70:
        print(score, "Grade C")
    else:
        print(score, "Fail")

# using break to exit early
numbers = [1, 2, 3]
for num in numbers:
    if num == 5:
        print("Found 5")
        break
else:
    print("5 not found")
