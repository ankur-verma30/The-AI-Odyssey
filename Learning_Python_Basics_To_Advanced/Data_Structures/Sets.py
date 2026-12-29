print("Learning Sets in Python")
my_set = {1, 2, 3, 4, 5}
print(f"Original Set: {my_set}")

# Adding Elements
my_set.add(6)
print(f"Set after Adding Element: {my_set}")

# Removing Elements
my_set.remove(3)
print(f"Set after Removing Element: {my_set}")

#Iterating through Set
print("Iterating through Set:")
for item in my_set:
    print(item)

# Set Operations
set_a = {1, 2, 3, 4}
set_b = {3, 4, 5, 6}
print(f"Set A: {set_a}")
print(f"Set B: {set_b}")

# Union
union_set = set_a.union(set_b) # The union of two sets is a set that contains all the unique elements from both sets. In other words, it combines the elements of both sets without duplicates.
print(f"Union of Set A and Set B: {union_set}")

# Intersection
intersection_set = set_a.intersection(set_b)
print(f"Intersection of Set A and Set B: {intersection_set}")

# Difference
difference_set = set_a.difference(set_b)
print(f"Difference of Set A and Set B: {difference_set}")

# Symmetric Difference
symmetric_difference_set = set_a.symmetric_difference(set_b) # The symmetric difference of two sets is the set of elements that are in either of the sets, but not in their intersection. In other words, it contains elements that are unique to each set.
print(f"Symmetric Difference of Set A and Set B: {symmetric_difference_set}")

# checking if an element exists in a set
element = 3
if element in my_set:
    print(f"{element} exists in the set.")
else:
    print(f"{element} does not exist in the set.")

#built-in functions for sets
print(f"Length of Set: {len(my_set)}")
print(f"Maximum Element in Set: {max(my_set)}")
print(f"Minimum Element in Set: {min(my_set)}")

#Creating empty set using set() function
print("Creating Empty Set using set() function:")
empty_set = set()
print(f"Empty Set: {empty_set}")

#Without using set() function, we can create an empty set using curly braces {}. However, this will create an empty dictionary instead of an empty set. To create an empty set using curly braces, we need to use the set() function.
print("Creating Empty Set using curly braces {}:")
empty_set = set()
print(f"Empty Set: {empty_set}")
