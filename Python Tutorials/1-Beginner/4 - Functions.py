# If you want to make a block of code re-usable without re-writing it every time,
# you can use a function. A function is a block of code that only runs when it is called.

def a_function(): # def is a keyword that tells Python you are defining a function.
    print("Hello from a function")

a_function()  # This will call the function and print "Hello from a function"

# You can also add parameters to a function so you can pass in values to be used inside the function.

def b_function(name, age): # name is a parameter that will be used inside the function.
    print("Hello" + " " + name + ", you are " + str(age) + " years old.")

# Functions can also have multiple parameters.

def c_function(*params): # params is a tuple of all arguments passed to the function.
    print("Hello" + " " + params[0] + ", you are " + str(params[1]) + " years old.")