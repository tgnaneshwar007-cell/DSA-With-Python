
"""
DSA With Python - Day 02
Topic: Array Traversal

Description:
Demonstrates how to traverse a list and access
each element using different Python approaches.

Author: Ram Kumar
"""


def traverse_array(numbers):
    """Print every element in the array."""
    print("Array elements:")

    for num in numbers:
        print(num)


def traverse_with_index(numbers):
    """Print elements along with their indexes."""
    print("\nElements with indexes:")

    for index in range(len(numbers)):
        print(f"Index {index}: {numbers[index]}")


def calculate_sum(numbers):
    """Calculate the sum of all array elements."""
    total = 0

    for num in numbers:
        total += num

    return total


def main():
    numbers = [10, 25, 5, 40, 15]

    print("Original Array:", numbers)

    traverse_array(numbers)
    traverse_with_index(numbers)

    print("\nSum of array elements:", calculate_sum(numbers))


if __name__ == "__main__":
    main()
