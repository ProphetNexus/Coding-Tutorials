# Python has several types of operators that allow you to perform various operations on variables/values. 
# Here are some of the most commonly used operators in Python:

x = 10
y = 3

#Arithmetic Operators
print("X = ", x, "Y = ", y)

print("Addition:", x + y)
print("Subtraction:", x - y)
print("Multiplication:", x * y)
print("Division:", x / y)
print("Floor Division:", x // y)
print("Modulus:", x % y)
print("Exponentiation:", x ** y)

# Addition (+) concatenates strings
greeting = "Hello" + " " + "World!"
print("Concatenation:", greeting)

laugh = "Ha " * 3
print("String Repetition:", laugh)



#Comparison Operators
print("\nComparison Operators:")
a = 5
b = 10
print("A = ", a, "B = ", b)

print("Equal:", a == b)
print("Not Equal:", a != b)
print("Greater Than:", a > b)
print("Less Than:", a < b)
print("Greater Than or Equal To:", a >= b)
print("Less Than or Equal To:", a <= b)



#Assignment Operators
print("Assignment Operators:")
c = 5
print("Initial value of C:", c)


c += 3  # c = c + 3
print("After c += 3:", c)

c -= 2  # c = c - 2
print("After c -= 2:", c)

c *= 4  # c = c * 4
print("After c *= 4:", c)

c /= 2  # c = c / 2
print("After c /= 2:", c)

c %= 3  # c = c % 3
print("After c %= 3:", c)

#Logical Operators
print("\nLogical Operators:")
p = True
q = False
print("P =", p, "Q =", q)
print("P AND Q:", p and q)
print("P OR Q:", p or q)
print("NOT P:", not p)