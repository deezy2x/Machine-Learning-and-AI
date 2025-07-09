from functions import get_item_names, get_item_costs, print_shopping_list
print("Developer: Dorien Fertil")
print("Program Requirements")
print("1. Capture user-entered shopping items")
print("2. Retrieve cost for each item")
print("3. Print items , cost, and total for all items")
print("4. Must preform data and range validatoin")
def main():
    items = get_item_names()
    costs = get_item_costs(items)
    print_shopping_list(items, costs)


if __name__ == "__main__":
    main()
