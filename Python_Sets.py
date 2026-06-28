# Sets 
## A set is a collection which is unordered, unchangeable*, and unindexed.
## Sets are written with curly brackets.    
thisset = {"apple", "banana", "cherry"}
print(thisset)
## Note: the set list is unordered, so you cannot be sure in which order the items will appear.
## Unchangeable, meaning that we cannot change the items after the set has been created, but we can add new items to a set.
## To add one item to a set use the add() method.
thisset.add("orange")
print(thisset)  
## To add more than one item to a set use the update() method.
thisset.update(["mango", "grapes"])
print(thisset)
## To remove an item in a set, use the remove(), or the discard() method.
## The only difference is that the remove() method will raise an error if the specified item does not exist, and the discard() method will not raise an error.
thisset.remove("banana")
print(thisset)
thisset.discard("grapes")
print(thisset)
## To remove the last item in a set, use the pop() method.
thisset.pop()
print(thisset)
## To clear the set, use the clear() method.
thisset.clear()
print(thisset)


x = {"apple", "banana", "cherry"}
y = {"google", "microsoft", "apple"}    
## The intersection_update() method will keep only the items that are present in both sets.
x.intersection_update(y)      
  
print(x) # will return {'apple'} because that is the only item that is present in both sets.

## The intersection() method will return a new set, that only contains the items that are present in both sets.

z = x.intersection(y)
print(z) # will return {'apple'} because that is the only item that is present in both sets.

## The symmetric_difference_update() method will keep only the items that are NOT present in both sets
x.symmetric_difference_update(y)
print(x)
## The symmetric_difference() method will return a new set, that contains only the items that are NOT present in both sets.
z = x.symmetric_difference(y)
print(z)
