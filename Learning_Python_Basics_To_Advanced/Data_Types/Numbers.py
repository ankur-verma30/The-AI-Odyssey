num = 10
print(type(num))  # Output: <class 'int'>

new_num = float(num)
print(type(new_num))  # Output: <class 'float'>

print("Arithmetic Operations in Python")
a = 10
b = 3
print(f"Addition: {a + b}")  # Output: 13
print(f"Subtraction: {a - b}")  # Output: 7
print(f"Multiplication: {a * b}")  # Output: 30
print(f"Division: {a / b}")  # Output: 3.3333333333333335
print(f"Floor Division: {a // b}")  # Output: 3
print(f"Modulus: {a % b}")  # Output: 1
print(f"Exponentiation: {a ** b}")  # Output: 1000

print("Comparison Operations in Python")
print(f"Equal: {a == b}")  # Output: False
print(f"Not Equal: {a != b}")  # Output: True
print(f"Greater Than: {a > b}")  # Output: True
print(f"Less Than: {a < b}")  # Output: False
print(f"Greater Than or Equal: {a >= b}")  # Output: True
print(f"Less Than or Equal: {a <= b}")  # Output: False

print("Increment and Decrement Operations in Python")
# Increment
a += 1  # Equivalent to a = a + 1
print(f"Incremented Value of a: {a}")  # Output: 11
# Decrement
a -= 1  # Equivalent to a = a - 1
print(f"Decremented Value of a: {a}")  # Output: 10
print(f"Absolute Value: {abs(-10)}")  # Output: 10
print(f"Power: {pow(2, 3)}")  # Output: 8
print(f"Square Root: {10 ** 0.5}")  # Output: 3.1622776601683795
print(f"Maximum: {max(10, 20)}")  # Output: 20
print(f"Minimum: {min(10, 20)}")  # Output: 10
print(f"Round: {round(3.14159, 2)}")  # Output: 3.14

print("convert string to number")
num_str = "10"
num = int(num_str)
print(f"Converted Number: {num}")  # Output: 10