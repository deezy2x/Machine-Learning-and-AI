# Create a tuple
my_tuple = (1, 'test', 3.14 , True)
print("Print my_tuple")
print(my_tuple)

# Print the tuple by unpacking
elem1, elem2, elem3, elem4 = my_tuple
print("Print my_tuple unpacking:")
print(f"elem1 = {elem1}")
print(f"elem2 = {elem2}")
print(f"elem3 = {elem3}")
print(f"elem4 = {elem4}")
# Display the number of tuple elements
print("\nNumber of elements in tuple:")
print(len(my_tuple))

# Print the third element (index 2)
print("\n Print Third element in tuple:")
print(my_tuple[2])

# Print a slice (second and third elements)
print('\n Print "slice" (second and third elements):')
print(my_tuple[1:3])

# Reassign the tuple using parentheses
my_tuple = (100, 200, 300)
print("\nreassign my_tuple using parentheses:")
print(my_tuple)

# Reassign the tuple using packing
x = 1
y = 2
z = 3
my_tuple = x, y, z
print("\nTuple after reassignment using packing:")
print(my_tuple)

# Delete the tuple
del my_tuple
print("\nTuple deleted.")
