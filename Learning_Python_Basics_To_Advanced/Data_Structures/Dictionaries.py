print("Learning Dictionaries in Python")
my_dict = {"name": "Alice", "age": 30, "city": "New York", "courses": ["Math", "Science", "History"]}
print(f"Original Dictionary: {my_dict}")

# Accessing Values
print(f"Name: {my_dict['name']}")
print(f"Age: {my_dict['age']}")
print(f"City: {my_dict['city']}")
print(f"Courses: {my_dict['courses']}")

# Adding Key-Value Pairs
my_dict["email"] = "alice@example.com"
print(f"Dictionary after adding email: {my_dict}")

# Removing Key-Value Pairs
del my_dict["age"]
print(f"Dictionary after removing age: {my_dict}")

# Iterating through Dictionary
print("Iterating through Dictionary:")
for key, value in my_dict.items():
    print(f"{key}: {value}")

# Checking if a Key exists
if "name" in my_dict:
    print("Name exists in the dictionary.")

# Built-in Functions for Dictionaries
print(f"Length of Dictionary: {len(my_dict)}")
print(f"Keys of Dictionary: {list(my_dict.keys())}")
print(f"Values of Dictionary: {list(my_dict.values())}")

# Creating Empty Dictionary using dict() function
print("Creating Empty Dictionary using dict() function:")
empty_dict = dict()
print(f"Empty Dictionary: {empty_dict}")

# Without using dict() function, we can create an empty dictionary using curly braces {}.
print("Creating Empty Dictionary using curly braces {}:")
empty_dict = {}
print(f"Empty Dictionary: {empty_dict}")

#Using the get() method to access values
print(f"Accessing name using get(): {my_dict.get('name')}")
print(f"Accessing age using get(): {my_dict.get('age')}")
print(f"Accessing city using get(): {my_dict.get('city')}")
print(f"Accessing courses using get(): {my_dict.get('courses')}")
print(f"Accessing email using get(): {my_dict.get('email')}")
print(f"Accessing non-existing key using get(): {my_dict.get('non_existing_key', 'Key not found')}")