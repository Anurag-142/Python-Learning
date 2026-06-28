# Diffence between List and Tuple and Set in Python
# List is a mutable data structure, which means that you can change the elements of a list after it has been created.
# Tuple is an immutable data structure, which means that you cannot change the elements of a tuple after it has been created.
# Set is an unordered collection of unique elements, which means that you cannot have duplicate elements in a set and the order of the elements is not guaranteed.          
# Lists are defined using square brackets [], while tuples are defined using parentheses () and sets are defined using curly braces {}.
# Lists are ordered, which means that the elements in a list have a specific order and can be accessed using their index. Tuples are also ordered, while sets are unordered.
# Lists can contain duplicate elements, while tuples and sets cannot contain duplicate elements.    
# Lists are mutable, which means that you can change the elements of a list after it has been created. Tuples are immutable, which means that you cannot change the elements of a tuple after it has been created. Sets are also mutable, which means that you can add or remove elements from a set after it has been created.     
# Give Example of List, Tuple and Set in Python
# List Example  
thislist = ["apple", "banana", "cherry"]
print(thislist) 
# Tuple Example
thistuple = ("apple", "banana", "cherry")
print(thistuple)
# Set Example
thisset = {"apple", "banana", "cherry"}
print(thisset)

# Note: the set list is unordered, so you cannot be sure in which order the items will appear.
# give what can be done with List, Tuple and Set in Python
# List can be modified, you can add, remove, or change elements in a list. You can also sort a list and reverse a list.
# Tuple cannot be modified, you cannot add, remove, or change elements in a tuple. You can also sort a tuple and reverse a tuple.
# Set can be modified, you can add or remove elements from a set. You can also perform set operations like union, intersection, difference, and symmetric difference on sets.
# Give Example of what can be done with List, Tuple and Set in Python
# List Example  
thislist = ["apple", "banana", "cherry"]
thislist.append("orange")
print(thislist) 
# Tuple Example
thistuple = ("apple", "banana", "cherry")
# thistuple.append("orange") # This will raise an error because tuples are immutable
print(thistuple)
# Set Example
thisset = {"apple", "banana", "cherry"}
thisset.add("orange")
print(thisset)
