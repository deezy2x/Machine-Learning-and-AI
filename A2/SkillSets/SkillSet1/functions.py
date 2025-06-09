# First list with some example elements
my_list = ['1', 'test',  3.14, True]

# Print original list
print("Print List1:")
print(my_list)

# Add a special character to the end of the list
my_list.append('@')
print("\nAppend '@' charecter to the end of list1")
print(my_list)

# Add a number to the beginning of the list
my_list.insert(0, 6)
print("\nInsert number 6 at the begining of list")
print(my_list)

# Display the number of elements in the list
print("\nNumber of list1 Elements:")
print(len(my_list))

# Reverse the list
my_list.reverse()
print("\nReverse list1")
print(my_list)

# Remove the last element
my_list.pop()
print("\nAfter removing last list1 element:")
print(my_list)

# Delete the second element (index 1)
del my_list[1]
print("\nDeleting the second element:")
print(my_list)

# Delete a specific value, for example 'banana'
if 3.14 in my_list:
    my_list.remove(3.14)
print("\nAfter deleting the specific value 'banana':")
print(my_list)

# Delete all elements
my_list.clear()
print("\nAfter deleting all elements:")
print(my_list)

# Second list of strings
string_list = ['test', 'a', 'new', 'list']

# Sort alphabetically
string_list.sort()
print("\nSecond list sorted alphabetically:")
print(string_list)

# Sort reverse alphabetically
string_list.sort(reverse=True)
print("\nSecond list sorted reverse alphabetically:")
print(string_list)
