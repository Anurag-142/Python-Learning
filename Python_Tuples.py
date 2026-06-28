# Tuples    
# A tuple is a collection which is ordered and unchangeable. In Python tuples are written with round brackets.  
# Create a Tuple:
thistuple = ("apple", "banana", "cherry")       
print(thistuple)
# Access Tuple Items
# You can access tuple items by referring to the index number, inside square brackets:
print(thistuple[1])
# Change Tuple Values
# Once a tuple is created, you cannot change its values. Tuples are unchangeable, or immutable as it also is called. But there is a workaround. You can convert the tuple into a list, change the list, and convert the list back into a tuple.
# Convert the tuple into a list to be able to change it:    
x = list(thistuple)
x[1] = "kiwi"
thistuple = tuple(x)
print(thistuple)
# Loop Through a Tuple
# You can loop through the items of a tuple by using a for loop:
for x in thistuple:
  print(x)  
# Tuple Length
# To determine how many items a tuple has, use the len() function:
print(len(thistuple))
# Create a Tuple With One Item
# To create a tuple with only one item, you have to add a comma after the item, otherwise Python will not recognize it as a tuple.
thistuple = ("apple",)
print(type(thistuple))
# NOT a tuple
thistuple = ("apple")
print(type(thistuple))
# Remove Items
# Note: You cannot remove items in a tuple, but you can delete the tuple completely:    
del thistuple
print(thistuple)

