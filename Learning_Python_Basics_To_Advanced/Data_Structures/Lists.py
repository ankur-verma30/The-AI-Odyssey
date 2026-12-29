print("Learning Lists in Python")
my_list = [1, 2, 3, 4, 5]
print(f"Original List: {my_list}")

# Accessing Elements
print(f"First Element: {my_list[0]}")
print(f"Last Element: {my_list[-1]}")

# Modifying Elements
my_list[0] = 10
print(f"Modified List: {my_list}")

# Adding Elements
my_list.append(6)
print(f"List after Adding Element: {my_list}")

# Removing Elements
my_list.remove(3)
print(f"List after Removing Element: {my_list}")

#Inserting Elements
my_list.insert(2, 15)
print(f"List after Inserting Element: {my_list}")

#Extending List
my_list.extend([7, 8, 9])
print(f"List after Extending: {my_list}") # difference between append and extend is that append adds a single element to the end of the list, while extend adds multiple elements from another iterable (like a list) to the end of the list.

# Slicing
print(f"Slice of List: {my_list[1:4]}")

# Length of List
print(f"Length of List: {len(my_list)}")

# Sorting
my_list.sort()
print(f"Sorted List: {my_list}")

# Sorting in Reverse Order
my_list.sort(reverse=True)
print(f"Sorted List in Reverse Order: {my_list}")

#to prevent on modifying the original list, we can use the sorted() function which returns a new sorted list without changing the original list.
# Sorting using sorted() function
sorted_list = sorted(my_list)
print(f"Sorted List using sorted() function: {sorted_list}")

#to reverse while doing the sorting using sorted() function, we can use the reverse parameter of the sorted() function and set it to True.
# Sorting in Reverse Order using sorted() function
sorted_list_reverse = sorted(my_list, reverse=True)
print(f"Sorted List in Reverse Order using sorted() function: {sorted_list_reverse}")

# Reversing
my_list.reverse()
print(f"Reversed List: {my_list}")

#Iterating through List
print("Iterating through List:")
for item in my_list:
    print(item)

#Using other type of iteration through List
print("Using for loop with index to iterate through List:")
for i in range(len(my_list)):
    print(f"Index: {i}, Value: {my_list[i]}")

#using enumerate() function to iterate through List with index and value
print("Using enumerate() function to iterate through List with index and value:")
for index, value in enumerate(my_list):
    print(f"Index: {index}, Value: {value}")

#passsing a start parameter to the enumerate() function to start the index from a specific number
print("Using enumerate() function with start parameter to iterate through List with index and value:")
for index, value in enumerate(my_list, start=1):
    print(f"Index: {index}, Value: {value}")


#convert list to string using join() function
print("Converting List to String using join() function:")
my_list_str = ',  '.join(map(str, my_list))
print(f"List as String: {my_list_str}")

print("Using list as stack and queue in Python")
# Using List as Stack
stack = []
stack.append(1)
stack.append(2)
stack.append(3)
print(f"Stack after pushing elements: {stack}")
stack.pop()
print(f"Stack after popping an element: {stack}")

# Using List as Queue
from collections import deque
queue = deque()
queue.append(1)
queue.append(2)
queue.append(3)
print(f"Queue after enqueueing elements: {list(queue)}")
queue.popleft()
print(f"Queue after dequeueing an element: {list(queue)}")

#Creating empty list using list() function
print("Creating Empty List using list() function:")
empty_list = list()
print(f"Empty List: {empty_list}")

#Without using list() function, we can create an empty list using square brackets [].
print("Creating Empty List using square brackets []:")
empty_list = []
print(f"Empty List: {empty_list}")
