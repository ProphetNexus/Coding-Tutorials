# Please note True/False must be capitalized in Python.
# Another method will be demonstrated later to handle boolean values in a more user-friendly way.

# Python uses If/elif/else statements,While loops, and for loops
# to handle conditional logic. The syntax is as follows:

# The input() function is used to get user input. 
# In this case, we are asking the user to enter "True" or "False" for two conditions.

first_condition = input("Enter True or False for the first condition: ")
second_condition = input("Enter True or False for the second condition: ")
list_of_conditions = [first_condition, second_condition] # This creates a list of the two conditions

if first_condition == "True": # This checks the condition
    print("The first condition is True")
elif second_condition == "True": # This checks the second condition if the first one is False
    print("The first condition is false, the second condition is True")
else: # This block executes if both conditions are False
    print("No conditions are True")

# A while loop allows you to execute a block of code 
# repeatedly as long as a condition is true.
# The syntax is as follows:

while first_condition == "True": # This loop will continue to execute as long as the first condition is True
    print("This will keep printing as long as the first condition is True")
    first_condition = input("Enter True or False for the first condition: ")

# A For loop is used to iterate over a sequence (like a list, tuple, or string).
for condition in list_of_conditions: # This will iterate over each condition in the list
    print("The current condition is:", condition) # This will print the current condition in the loop