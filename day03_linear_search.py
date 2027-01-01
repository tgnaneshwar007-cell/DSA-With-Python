
# Day 03 - DSA with Python

# Example 1: Linear Search

numbers = [10, 20, 30, 40, 50]

target = 30

found = False

for i in range(len(numbers)):
    if numbers[i] == target:
        print("Element found at index:", i)
        found = True
        break

if not found:
    print("Element not found")


# Example 2: Search for an Element in a List

numbers = [5, 15, 25, 35, 45]

target = 25

for i in range(len(numbers)):
    if numbers[i] == target:
        print("Found:", target)
        print("Position:", i + 1)
        break
else:
    print("Element not found")
