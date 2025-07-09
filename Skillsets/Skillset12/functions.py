# navigator_functions.py

import os

def print_menu():
    print("\n--- File System Navigator ---")
    print("1. List")
    print("2. Up")
    print("3. Down")
    print("4. Count")
    print("5. Size")
    print("6. Search")
    print("7. Quit")

def list_contents(current_path):
    try:
        items = os.listdir(current_path)
        print(f"\nContents of '{current_path}':")
        for item in items:
            full_path = os.path.join(current_path, item)
            tag = "[D]" if os.path.isdir(full_path) else "[F]"
            print(f"  {tag} {item}")
        print(f"\n Listed {len(items)} item(s).")
    except PermissionError:
        print("Permission denied while listing contents.")

def go_up(current_path):
    new_path = os.path.dirname(current_path)
    print(f" Moved up to: {new_path}")
    return new_path

def go_down(current_path):
    subdir = input("Enter directory name to navigate into: ")
    target = os.path.join(current_path, subdir)
    if os.path.isdir(target):
        print(f" Entered directory: {target}")
        return target
    else:
        print(" Invalid directory name or not a directory.")
        return current_path

def count_items(current_path):
    try:
        items = os.listdir(current_path)
        print(f" {len(items)} item(s) found in '{current_path}'.")
    except PermissionError:
        print(" Permission denied while counting items.")

def calculate_size(current_path):
    total_size = 0
    for dirpath, _, filenames in os.walk(current_path):
        for f in filenames:
            try:
                fp = os.path.join(dirpath, f)
                total_size += os.path.getsize(fp)
            except Exception:
                pass
    print(f" Total size of files in '{current_path}': {total_size / (1024 * 1024):.2f} MB")

def search_files(current_path):
    target = input("Enter file or folder name: ")
    matches = []
    for dirpath, dirnames, filenames in os.walk(current_path):
        for name in dirnames + filenames:
            if target.lower() in name.lower():
                matches.append(os.path.join(dirpath, name))

    if matches:
        print(f" Found {len(matches)} match(es):")
        for match in matches:
            print(f"  - {match}")
    else:
        print(" No matches found.")
