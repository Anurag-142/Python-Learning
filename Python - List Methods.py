# Python - List Methods
# List Methods
# Python has a set of built-in methods that you can use on lists. Here are some of the most commonly used list methods: 

# 1. append(): Adds an element to the end of the list.

my_list = [1, 2, 3] 

my_list.append(4)
print(my_list)  # Output: [1, 2, 3, 4]

# 2. insert(): Inserts an element at a specified position in the list.

my_list.insert(1, 10)
print(my_list)  # Output: [1, 10, 2, 3, 4]

# 3. remove(): Removes the first occurrence of a specified value from the list.

my_list.remove(10)
print(my_list)  # Output: [1, 2, 3, 4]

# 4. pop(): Removes and returns the element at a specified position in the list. If no index is specified, it removes and returns the last item.

popped_item = my_list.pop(2)
print(popped_item)  # Output: 3
print(my_list)  # Output: [1, 2, 4]

# 5. clear(): Removes all elements from the list.

my_list.clear()
print(my_list)  # Output: []

# 6. index(): Returns the index of the first occurrence of a specified value.

my_list = [1, 2, 3, 4]
index_of_3 = my_list.index(3)   
print(index_of_3)  # Output: 2

# 7. count(): Returns the number of occurrences of a specified value in the list.
my_list.append(2)
count_of_2 = my_list.count(2)
print(count_of_2)  # Output: 2

# 8. sort(): Sorts the elements of the list in ascending order. You can also specify the reverse parameter to sort in descending order.
my_list.sort()
print(my_list)  # Output: [1, 2, 2, 3, 4]
my_list.sort(reverse=True)
print(my_list)  # Output: [4, 3, 2, 2, 1]

# 9. reverse(): Reverses the order of the elements in the list.
my_list.reverse()
print(my_list)  # Output: [1, 2, 2, 3, 4]   

# 10. copy(): Returns a shallow copy of the list.
copied_list = my_list.copy()
print(copied_list)  # Output: [1, 2, 2, 3, 4]

# These are just a few of the many list methods available in Python. You can explore more methods in the official Python documentation.



