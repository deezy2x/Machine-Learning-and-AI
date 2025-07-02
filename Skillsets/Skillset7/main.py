
 #!/usr/bin/env python3
from functions import get_valid_input, generate_random_list, display_sorted_lists
print("Developer: Dorien Fertil")
print("1.Create psuedo-random list of number.")
print("2. Sort pseudo-random list of numbers.")
print("3. Must preform data and range validation.")
print("\n")
 
def main():
    length = get_valid_input()
    numbers = generate_random_list(length)
    display_sorted_lists(numbers) 
# Run the program
if __name__ == "__main__":
    main()
