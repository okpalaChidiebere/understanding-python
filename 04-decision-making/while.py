# while → used when looping depends on a condition


count = 1
while count <= 5:
    print(count)
    count += 1


number = 1
while number <= 10:
    if number % 2 == 0:
        print(number, "is even")
    else:
        print(number, "is odd")
    
    number += 1


# Using break (Exit Early)
count = 1
while True:
    print(count)
    
    if count == 5:
        break
    
    count += 1

# while with else; The else runs if the loop ends without a break.
count = 1

while count <= 3:
    print(count)
    count += 1
else:
    print("Loop finished normally")


# Using continue (Skip to Next Iteration)
number = 0
while number < 5:
    number += 1
    
    if number == 3:
        continue
    
    print(number)
