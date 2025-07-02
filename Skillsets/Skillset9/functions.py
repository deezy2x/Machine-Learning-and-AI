import random

def get_valid_bound(prompt):
    while True:
        try:
            value = int(input(prompt))
            if -1000 <= value <= 1000:
                return value
            else:
                print("Value must be between -1000 and 1000.")
        except ValueError:
            print("Please enter a valid integer.")

def guessing_game():
    print("== Pseudo-Random Number Guessing Game ==")
    target = random.randint(-1000, 1000)
    attempts = 0

    while True:
        print("\nEnter a range for me to guess the number:")
        low = get_valid_bound("Lower bound: ")
        high = get_valid_bound("Upper bound: ")

        if low > high:
            print("Lower bound must be less than or equal to upper bound.")
            continue

        guess = random.randint(low, high)
        attempts += 1
        print(f"My guess #{attempts}: {guess}")

        if guess < target:
            print("Too low!")
        elif guess > target:
            print("Too high!")
        else:
            print(f"🎉 Correct! The number was {target}. It took me {attempts} guesses.")
            break
