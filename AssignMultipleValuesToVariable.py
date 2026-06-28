# Assign multiple values to multiple variables in a single line
x, y, z = 5, 10, 15     
print(x)  # Output: 5
print(y)  # Output: 10
print(z)  # Output: 15
# In this example, we assigned the values 5, 10, and 15 to the variables x, y, and z respectively in a single line. This is a convenient way to assign multiple values to multiple variables at once. You can also use this syntax to swap the values of two variables without needing a temporary variable:
a = 1
b = 2
a, b = b, a  # Swap the values of a and b
print(a)  # Output: 2
print(b)  # Output: 1       
# You can also use this syntax to unpack values from a list or tuple into separate variables:
my_list = [1, 2, 3]     
x, y, z = my_list  # Unpack the values from the list into variables
print(x)  # Output: 1   
print(y)  # Output: 2
print(z)  # Output: 3   
# In this example, we have a list called my_list with three values. We unpack those values into the variables x, y, and z using the same syntax as before. This is a common technique for working with lists and tuples in Python.              

# You can also use this syntax to assign the same value to multiple variables at once:
x = y = z = 0  # Assign the value 0 to x, y, and z
print(x)  # Output: 0           
print(y)  # Output: 0
print(z)  # Output: 0
# In this example, we assigned the value 0 to the variables x, y, and z in a single line. This is a convenient way to initialize multiple variables with the same value.    
