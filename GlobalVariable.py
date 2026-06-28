# Global Variables in python
# Global variables are variables that are defined outside of a function and can be accessed from anywhere in the code.
# They are useful for storing values that need to be accessed by multiple functions or parts of the program.    
# Example of a global variable
global_variable = "I am a global variable"
# Function to access the global variable
def access_global_variable():
    print(global_variable)
# Calling the function to access the global variable
access_global_variable()
# Output: I am a global variable
# Modifying a global variable inside a function
def modify_global_variable():
    global global_variable  # Declare that we want to use the global variable
    global_variable = "I have been modified"
# Calling the function to modify the global variable
modify_global_variable()
# Accessing the modified global variable
access_global_variable()
# Output: I have been modified
