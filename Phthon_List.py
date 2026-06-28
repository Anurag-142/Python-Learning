# Python Lists
# Lists are used to store multiple items in a single variable.
# Creating a list

my_list = ["apple", "banana", "cherry"]
print("Original List:", my_list)

# Accessing list items
first_item = my_list[0]  # "apple"
second_item = my_list[1]  # "banana"
last_item = my_list[-1]  # "cherry"

print("First Item:", first_item)
print("Second Item:", second_item)
print("Last Item:", last_item)

# Modifying list items
my_list[1] = "orange"
print("Modified List:", my_list)

# Adding items to a list
my_list.append("grape")
print("List with Added Item:", my_list)

# Removing items from a list
my_list.remove("apple")
print("List with Removed Item:", my_list)

# List length
list_length = len(my_list)
print("List Length:", list_length)