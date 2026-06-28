# Dictionaries are used to store data values in key:value pairs. A dictionary is a collection which is ordered, changeable and does not allow duplicates.
# Dictionaries are written with curly brackets, and have keys and values.
thisdict = {
  "brand": "Ford",  
    "model": "Mustang",
    "year": 1964
}
print(thisdict) 
## Note: the items in a dictionary are ordered, changeable, and does not allow duplicates.
## To access the items in a dictionary, you can use the keys.   
x = thisdict["model"]
print(x)        
print(thisdict) # will return the whole dictionary, but if you want to return only the keys or values, you can use the keys() or values() method.
print(thisdict.keys()) # will return the keys of the dictionary.    
print(thisdict.values()) # will return the values of the dictionary.
## To change the value of a specific item, refer to the key name.
thisdict["year"] = 2018
print(thisdict)
## To add an item to the dictionary, use a new index key and assign a value to it.
thisdict["color"] = "red"
print(thisdict)
## To remove an item in a dictionary, use the pop() method, or the popitem() method.
## The only difference is that the pop() method will remove the item with the specified key name, and the popitem() method will remove the last inserted item.
thisdict.pop("model")   
print(thisdict)
thisdict.popitem()
print(thisdict)
## To clear the dictionary, use the clear() method.
thisdict.clear()
print(thisdict)

    
# Nested Dictionaries
## A dictionary can contain dictionaries, this is called nested dictionaries.   
myfamily = {
  "child1": {
    "name": "Emil",
    "year": 2004
  },
  "child2": {
    "name": "Tobias",
    "year": 2007
  },
  "child3": {
    "name": "Linus",
    "year": 2011
  }
}   

print(myfamily) 

###################################
child1 = {
  "name" : "Emil",
  "year" : 2004
}
child2 = {
  "name" : "Tobias",
  "year" : 2007
}
child3 = {
  "name" : "Linus",
  "year" : 2011
}

myfamily = {
  "child1" : child1,
  "child2" : child2,
  "child3" : child3
}
print(myfamily) # Output Result give me that 

# Output Result
# {'child1': {'name': 'Emil', 'year': 2004}, 'child2': {'name': 'Tobias', 'year': 2007}, 'child3': {'name': 'Linus', 'year': 2011}} 
# Note: the result will be the same as the previous example, but the code is more organized and easier to read.
