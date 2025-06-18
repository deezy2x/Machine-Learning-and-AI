def create_sets():
    set1 = {True, 2, 3.14, 'test'}
    set2 = set([True, 2, 3.14, 'test'])
    tuple_data = (True, 2, 3.14, 'test')
    set3 = set(tuple_data)

    return set1, set2, set3

def print_set_info(set1, set2, set3):
    print("Set1:", set1)
    print("Type of set1:", type(set1))
    print("\nSet2:", set2)
    print("Type of set2:", type(set2))
    print("\nSet3:", set3)
    print("Type of set3:", type(set3))
    print("\nNumber of elements in set1:", len(set1))

def modify_set(set1):
    set1.add(5)
    print("Added 5 to set1:", set1)
    print("Updated number of elements in set1:", len(set1))

    # Reassign a new version of set1
    set1 = {2, 3.14, 3, 5, 4, 'test'}
    set1.discard(4)
    print("\nDiscard 4:", set1)
    print("Length:", len(set1))

    set1.remove('test')
    print("\nRemove 'test':", set1)
    print("Length:", len(set1))

    print("\nMinimum value:", min(set1))
    print("Maximum value:", max(set1))

    print("Set1 Elements:", set1)
    print("Sum of set1 values:", sum(set1))

    set1.clear()
    print("\nCleared all elements from set1.")
    print("Number of elements in set1 after clearing:", len(set1))
