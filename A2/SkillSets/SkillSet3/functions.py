# Create set1 using curly braces with 4 values
set1 = {True, 2, 3.14, 'test'}
print("Set1:", set1)
print("Type of set1:", type(set1))

# Create another set using the set() function
set2 = set([True, 2, 3.14, 'test'])
print("\nSet2:", set2)
print("Type of set2:", type(set2))

# Create a third set from a tuple using set()
tuple_data = (True, 2, 3.14, 'test')
set3 = set(tuple_data)
print("\nSet3:", set3)
print("Type of set3:", type(set3))

# Print number of elements in set1
print("\nNumber of elements in set1:", len(set1))

# Add an element to set1
set1.add(5)
print("Added 5 to set1:", set1)

# Display updated number of elements in set1
print("Updated number of elements in set1:", len(set1))

set1 = { 2, 3.14, 3, 5,4, 'test'}
# Discard the fourth element (which was 40 originally)
set1.discard(4)
print("\nDiscard 4", set1)
print("Length:", len(set1))

# Remove the fifth element (which was added as 50)
set1.remove('test')
print("\nRemove test", set1)
print("Length:", len(set1))

# Display minimum and maximum values
print("\nMinimum value:", min(set1))
print("Maximum value:", max(set1))

# Display elements
print("set1 Elements:", set1)

# Display sum of values
print("Sum of set1 values :", sum(set1))

# Delete all elements in set1
set1.clear()
print("\nCleared all elements from set1.")

# Print number of elements after clearing
print("Number of elements in set1 after clearing:", len(set1))
