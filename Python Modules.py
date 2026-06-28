# Python Modules
# A module in Python is a file containing Python definitions and statements. It allows you to organize your code into separate files and reuse code across different projects. You can create your own modules or use built-in modules provided by Python.
# To create a module, simply create a Python file with a .py extension and define your functions, classes, or variables in that file. For example, let's create a module called my_module.py:
# my_module.py
def greet(name):
    return f"Hello, {name}!"

# To use this module in another Python file, you can import it using the import statement. For example:
# main.py
import my_module
name = "Alice"
greeting = my_module.greet(name)
print(greeting)  # Output: Hello, Alice!    