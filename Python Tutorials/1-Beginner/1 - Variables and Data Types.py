# Python has several built-in data types that can be categorized into different classes. 
# Here are some of the most commonly used data types in Python:

# Numeric Types
my_int = 42                 # int (integer)
my_float = 3.14             # float (floating-point)
my_complex = 2 + 3j         # complex (complex number)

# Text Sequence Type
my_str = "Hello, Python!"   # str (string)

# Sequence Types
my_list = [1, "apple", 3.5] # list (ordered, mutable)
my_tuple = (10, 20, 30)     # tuple (ordered, immutable)
my_range = range(5)         # range (sequence of numbers: 0 to 4)

# Mapping Type
my_dict = {"name": "Alice", # dict (key-value pairs)
           "age": 30}

# Set Types
my_set = {1, 2, 3, 3}       # set (unordered, unique items -> {1, 2, 3})
my_frozen = frozenset([1, 2]) # frozenset (immutable set)

# Boolean Type
my_bool = True              # bool (True or False)

# Binary Types
my_bytes = b"Hello"         # bytes (immutable sequence of bytes)
my_bytearray = bytearray(5) # bytearray (mutable sequence of bytes)
my_memoryview = memoryview(b"Hello") # memoryview (memory buffer access)

# None Type
my_none = None              # None (absence of a value)


print(my_int, my_float, my_complex)          # This line prints the numeric types to the console.
print(my_str)                                # This line prints the string to the console.
print(my_list, my_tuple, my_range)           # This line prints the sequence types to the console.
print(my_dict)                               # This line prints the dictionary to the console.
print(my_set, my_frozen)                     # This line prints the set types to the console.
print(my_bool)                               # This line prints the boolean value to the console.
print(my_bytes, my_bytearray, my_memoryview) # This line prints the binary types to the console.
print(my_none)                               # This line prints the None value to the console.