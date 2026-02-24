

empty = {}      # ❌ This creates a dictionary
empty = set()   # ✅ This creates an empty set

nums = {1, 2, 3}

nums.add(4)
nums.remove(2)

print(nums)  # Output: {1, 3, 4}

# Set Operations
a = {1, 2, 3}
b = {3, 4, 5}
print(a.union(b))         # {1, 2, 3, 4, 5}
print(a | b)   # {1, 2, 3, 4, 5}
print(a.intersection(b))  # {3}
print(a & b)   # {3}
print(a.difference(b))    # {1, 2}
print(a - b)   # {1, 2}
print(a.symmetric_difference(b))  # {1, 2, 4, 5}
print(a ^ b)   # {1, 2, 4, 5}

# Membership Check (Very Fast)
print(3 in nums)  # True
print(5 in nums)  # False