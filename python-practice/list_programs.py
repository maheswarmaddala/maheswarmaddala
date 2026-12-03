"""Beginner-friendly list practice programs."""

def linear_search(numbers, target):
    for index, number in enumerate(numbers):
        if number == target:
            return index
    return -1

def count_greater_than(numbers, value):
    count = 0
    for number in numbers:
        if number > value:
            count += 1
    return count

def calculate_average(numbers):
    if not numbers:
        raise ValueError("Cannot average an empty list.")
    return sum(numbers) / len(numbers)

def find_all_indices(numbers, target):
    return [i for i, number in enumerate(numbers) if number == target]

def find_missing_numbers(numbers, start, end):
    existing = set(numbers)
    return [n for n in range(start, end + 1) if n not in existing]

def second_largest(numbers):
    unique = sorted(set(numbers))
    if len(unique) < 2:
        raise ValueError("At least two distinct numbers are required.")
    return unique[-2]

if __name__ == "__main__":
    values = [10, 20, 30, 20, 40, 50]
    print("Index of 30:", linear_search(values, 30))
    print("Count greater than 25:", count_greater_than(values, 25))
    print("Average:", calculate_average(values))
    print("Indexes of 20:", find_all_indices(values, 20))
    print("Missing:", find_missing_numbers([1, 2, 4, 6, 7, 9], 1, 9))
    print("Second largest:", second_largest(values))
