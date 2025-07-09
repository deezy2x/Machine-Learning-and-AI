# main.py

import os
from functions import (
    print_menu,
    list_contents,
    go_up,
    go_down,
    count_items,
    calculate_size,
    search_files
)

def main():
    current_path = os.getcwd()
    
    while True:
        print(f"\n📂 Current Directory: {current_path}")
        print_menu()
        choice = input("Enter command number: ").strip()
        
        if choice == "1":
            list_contents(current_path)
        elif choice == "2":
            current_path = go_up(current_path)
        elif choice == "3":
            current_path = go_down(current_path)
        elif choice == "4":
            count_items(current_path)
        elif choice == "5":
            calculate_size(current_path)
        elif choice == "6":
            search_files(current_path)
        elif choice == "7":
            print("Exiting program. Goodbye!")
            break
        else:
            print("Invalid input. Please enter a number between 1 and 7.")

if __name__ == "__main__":
    main()
