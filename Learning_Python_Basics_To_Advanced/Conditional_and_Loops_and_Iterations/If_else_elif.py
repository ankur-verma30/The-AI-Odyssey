print("Learning If, Else, and Elif Statements in Python")

# Example of If Statement
x = 10
if x > 5:
    print("x is greater than 5")

# Example of If-Else Statement
y = 3
if y % 2 == 0:
    print("y is even")
else:
    print("y is odd")

# Example of If-Elif-Else Statement
z = 15
if z < 10:
    print("z is less than 10")
elif z < 20:
    print("z is between 10 and 20")
else:
    print("z is 20 or greater")

#Interview trick questions:
# Question 1: What will be the output of the following code snippet?
a = 5
if a > 10:
    print("a is greater than 10")
elif a > 5:
    print("a is greater than 5")
else:
    print("a is 5 or less")
# Output: "a is 5 or less" because the first condition is false, the second condition is also false, so it goes to the else block.

# Question 2: What will be the output of the following code snippet?
b = 8
if b > 10:
    print("b is greater than 10")
elif b > 5:
    print("b is greater than 5")
else:
    print("b is 5 or less")
# Output: "b is greater than 5" because the first condition is false, but the second condition is true, so it executes that block and does not check the else block.

# Question 3: What will be the output of the following code snippet?
c = 12
if c > 10:
    print("c is greater than 10")
elif c > 5:
    print("c is greater than 5")
else:
    print("c is 5 or less")
# Output: "c is greater than 10" because the first condition is true, so it executes that block and does not check the elif or else blocks.

print("Learning Boolean Values in Python")
# Example of Boolean Values
is_true = True
is_false = False
print(f"is_true: {is_true}, is_false: {is_false}")

# Difference between Boolean values and is operator
# The 'is' operator checks for identity, meaning it checks if two variables point to the same object in memory. Boolean values (True and False) are singleton objects in Python, so using the 'is' operator with them will always return True if both variables are either True or False.
# Example:
x = True
y = True
print(x is y)  # Output: True

#Python does not have switch case statements like some other programming languages. Instead, we can use if-elif-else statements to achieve similar functionality. Here's an example of how to implement a switch-case-like structure using if-elif-else statements:
# Example of Switch Case using If-Elif-Else
day = "Monday"
if day == "Monday":
    print("Today is Monday")
elif day == "Tuesday":
    print("Today is Tuesday")
elif day == "Wednesday":
    print("Today is Wednesday")
elif day == "Thursday":
    print("Today is Thursday")
elif day == "Friday":
    print("Today is Friday")
elif day == "Saturday":
    print("Today is Saturday")
elif day == "Sunday":
    print("Today is Sunday")


#Truthy and Falsy Values in Python
# In Python, certain values are considered "truthy" or "falsy" when evaluated in a boolean context. Truthy values are those that evaluate to True, while falsy values evaluate to False.
#Here are some examples of truthy and falsy values:

# Truthy Values:
# Non-empty strings (e.g., "Hello", "Python")
# Non-zero numbers (e.g., 1, -1, 3.14)
# Non-empty lists, tuples, sets, and dictionaries (e.g., [1, 2], (1, 2), {1, 2}, {"key": "value"})

# Falsy Values:
# Empty strings (e.g., "", '')
# Zero (e.g., 0, 0.0)
# Empty lists, tuples, sets, and dictionaries (e.g., [], (), {}, set())
# None (the NoneType object)
