print("Learning Tuples in Python")
my_tuple = (1, 2, 3, 4, 5)
print(f"Original Tuple: {my_tuple}")

# Accessing Elements
print(f"First Element: {my_tuple[0]}")
print(f"Last Element: {my_tuple[-1]}")

# my_tuple[0] = 10  # This will raise an error because tuples are immutable abd it does not support item assignment.
print(f"Modified Tuple: {my_tuple}")

tuple_1= ('History', 'Maths', 'Science', 'English', 'Geography')
tuple_2= ('Physics', 'Chemistry', 'Biology')

print(f"Tuple 1: {tuple_1}")
print(f"Tuple 2: {tuple_2}") # We can assign a new tuple to the variable tuple_2, but we cannot modify the existing tuple_2.

tuple_2=tuple_1
print(f"Tuple 1: {tuple_1}")
print(f"Tuple 2: {tuple_2}")

#Looping through a Tuple
print("Looping through Tuple 1:")
for subject in tuple_1:
    print(subject)

print("Looping in another way through Tuple 1:")
for i in range(len(tuple_1)):
    print(tuple_1[i])

# Creating empty tuple using tuple() function
print("Creating Empty Tuple using tuple() function:")
empty_tuple = tuple()
print(f"Empty Tuple: {empty_tuple}")

# Without using tuple() function, we can create an empty tuple using parentheses ().
print("Creating Empty Tuple using parentheses ():")
empty_tuple = ()
print(f"Empty Tuple: {empty_tuple}")