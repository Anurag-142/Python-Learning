# Data Types in Python
# 1. Numeric Types
# a. int: Represents integer values.
x = 10
# b. float: Represents floating-point numbers (decimal values).
y = 3.14
# c. complex: Represents complex numbers with a real and imaginary part.
z = 2 + 3j
# 2. Sequence Types
# a. list: An ordered, mutable collection of items.
my_list = [1, 2, 3, 'hello']
# b. tuple: An ordered, immutable collection of items.
my_tuple = (1, 2, 3, 'world')
# c. range: Represents a sequence of numbers, commonly used in loops.
my_range = range(0, 10)
# 3. Text Type
# a. str: Represents a sequence of characters (text).
my_string = "Hello, World!"
# 4. Mapping Type
# a. dict: Represents a collection of key-value pairs.
my_dict = {'name': 'Alice', 'age': 30}
# 5. Set Types
# a. set: Represents an unordered collection of unique items.
my_set = {1, 2, 3, 4}
# b. frozenset: Represents an immutable version of a set.
my_frozenset = frozenset([1, 2, 3, 4])
# 6. Boolean Type
# a. bool: Represents a value that can be either True or False.
is_valid = True
# 7. Binary Types
# a. bytes: Represents a sequence of bytes (immutable).
my_bytes = b'Hello'
# b. bytearray: Represents a mutable sequence of bytes.
my_bytearray = bytearray(b'Hello')
# c. memoryview: Represents a view of a byte array.
my_memoryview = memoryview(my_bytearray)
# 8. None Type
# a. NoneType: Represents the absence of a value or a null value.
my_none = None
# Example of using different data types
print("Integer:", x)

print("Float:", y)
print("Complex:", z)    
print("List:", my_list)
print("Tuple:", my_tuple)
print("Range:", list(my_range))
print("String:", my_string)
print("Dictionary:", my_dict)

print("Set:", my_set)
print("Frozenset:", my_frozenset)
print("Boolean:", is_valid)
print("Bytes:", my_bytes)
print("Bytearray:", my_bytearray)
print("Memoryview:", my_memoryview)
print("None:", my_none)

    # Output:
    # Integer: 10
    # Float: 3.14
    # Complex: (2+3j)
    # List: [1, 2, 3, 'hello']
    # Tuple: (1, 2, 3, 'world')
    # Range: [0, 1, 2, 3, 4, 5, 6, 7, 8, 9]
    # String: Hello, World!
    # Dictionary: {'name': 'Alice', 'age': 30}
    # Set: {1, 2, 3, 4}
    # Frozenset: frozenset({1, 2, 3, 4})
    # Boolean: True
    # Bytes: b'Hello'
    # Bytearray: bytearray(b'Hello')
    # Memoryview: <memory at 0x...>
    # None: None    