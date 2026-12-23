
def second_largest(numbers):
    unique_numbers = sorted(set(numbers), reverse=True)

    if len(unique_numbers) < 2:
        return None

    return unique_numbers[1]


numbers = [4,7,2,7,5]

print("Second largest number:", second_largest(numbers))
