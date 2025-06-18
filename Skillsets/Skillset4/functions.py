def dictionary_demo():
    # Create a data dictionary with 5 key:value pairs
    data = {
        "Alaska": "Juneau",
        "Texas": "Austin",
        "California": "Sacremento",
        "Montana": "Helena",
        "New Mexico": "Santa Fe"
    }

    # Print the whole dictionary
    print(data)

    # Print its data structure type
    print(type(data))

    # Display all the keys
    print("Keys:", data.keys())

    # Display all the values
    print("Values:", data.values())

    # Print a value using a key
    print("Juneau:", data["Alaska"])

    # Print the total number of items in the dictionary
    print("Total items:", len(data))

    # Add another item
    data["Arizona"] = "Pheonix"
    print("After adding an item:", data)

    # Delete the same element
    del data["Arizona"]
    print("After deleting the added item:", data)

    # Delete the whole dictionary
    data.clear()
    print("After deleting everything:", data)
