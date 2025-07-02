import random

def get_valid_input():
    while True:
        try:
            user_input = int(input("Input: "))
            if 1 <= user_input <= 10:
                return user_input
            else:
                print("Input must be between 1 and 10.")
        except ValueError:
            print("Please enter a number.")

def generate_random_list(length):
    return [random.randint(0, 100) for _ in range(length)]

def display_sorted_lists(numbers):
    print("Generated List:", numbers)
    print("Ascending Order:", sorted(numbers))
    print("Descending Order:", sorted(numbers, reverse=True))
