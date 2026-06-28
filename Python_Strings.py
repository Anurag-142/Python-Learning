# Python Strings
# Strings are used to store text data in Python. They are enclosed in either single quotes (' ') or double quotes (" ").
# Creating a string

my_string = "Hello, World!"

# Accessing characters in a string

first_character = my_string[0]  # 'H'
last_character = my_string[-1]  # '!'

# String concatenation

greeting = "Hello"
name = "Alice"
full_greeting = greeting + ", " + name + "!"  # 'Hello, Alice!'

# String formatting

age = 30
formatted_string = f"{name} is {age} years old."  # 'Alice is 30 years old.'

# String methods

upper_string = my_string.upper()  # 'HELLO, WORLD!' 
lower_string = my_string.lower()  # 'hello, world!'
split_string = my_string.split(", ")  # ['Hello', 'World!']

# String slicing
# String slicing allows you to extract a portion of a string by specifying a range of indices.
# The syntax for slicing is: string[start:end], where 'start' is the index of the first character to include, and 'end' is the index of the first character to exclude.
# more examples of slicing
substring = my_string[0:5]  # 'Hello'
substring2 = my_string[7:12]  # 'World'
substring3 = my_string[0:12:2]  # 'Hlo ol!'

# String length

string_length = len(my_string)  # 13

# String immutability
# Strings in Python are immutable, which means that once a string is created, it cannot be changed.
# To modify a string, you need to create a new string.

new_string = my_string.replace("World", "Python")  # 'Hello, Python!'

# String escape characters

escaped_string = "This is a string with a newline character.\nAnd this is on a new line."

# Output the results

print("Original String:", my_string)
print("First Character:", first_character)  
print("Last Character:", last_character)
print("Full Greeting:", full_greeting)  
print("Formatted String:", formatted_string)
print("Uppercase String:", upper_string)
print("Lowercase String:", lower_string)        
print("Split String:", split_string)
print("Substring:", substring)
print("Substring 2:", substring2)
print("Substring 3:", substring3)           
print("String Length:", string_length)
print("New String:", new_string)
print("Escaped String:", escaped_string)


txt = f"The price is {20 * 59} dollars"
print(txt)
    