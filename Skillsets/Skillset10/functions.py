# functions.py

def get_valid_cost(item_name):
    while True:
        cost_str = input(f"Cost for '{item_name}': $")
        try:
            cost = float(cost_str)
            if 0.01 <= cost <= 10000:
                return cost
            else:
                print("Cost must be between $0.01 and $10,000. Please try again.")
        except ValueError:
            print("Invalid input. Please enter a valid number.")

def get_item_names(count=4):
    items = []
    print(f"Enter the names of {count} shopping items:")
    for i in range(count):
        while True:
            item = input(f"Item {i+1} name: ").strip()
            if item:
                items.append(item)
                break
            else:
                print("Item name cannot be empty. Please try again.")
    return items

def get_item_costs(items):
    print("\nNow enter the cost for each item:")
    costs = []
    for item in items:
        cost = get_valid_cost(item)
        costs.append(cost)
    return costs

def print_shopping_list(items, costs):
    print("\n{:<20} {:>10}".format("Item", "Cost ($)"))
    print("-" * 30)
    total = 0.0
    for item, cost in zip(items, costs):
        print("{:<20} {:>10.2f}".format(item, cost))
        total += cost
    print("-" * 30)
    print("{:<20} {:>10.2f}".format("Total", total))
