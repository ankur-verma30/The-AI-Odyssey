message = "Hello's, World!"
my_message_string = message.upper()

multiline_message = """This is a multiline message that spans multiple lines.
It can contain various characters, including 'single quotes' and "double quotes".
You can also include special characters like newlines (\n) and tabs (\t).
Here's an example of a multiline message:
Line 1: This is the first line.Line 2: This is the second line.
Line 3: This is the third line.
You can also include emojis 😊, symbols ©, and other Unicode characters.
Feel free to customize this message as needed!"""

print(message)
print(my_message_string)
print(multiline_message)

#Length of the multiline message
length_of_multiline_message = len(multiline_message)
print(f"The length of the multiline message is: {length_of_multiline_message}")


print("Concepts with Slicing in Strings in python")
print(message[0:5])  # Output: Hello
print(message[7:])   # Output: World!
print(message[:5])   # Output: Hello
print(message[-6:])  # Output: World! --> how this happens: -6 means starting from the 6th character from the end of the string, which is 'W', and it goes to the end of the string.

print("Concepts with String Methods in python")
# String Methods
print(message.lower())  # Output: hello's, world!
print(message.capitalize())  # Output: Hello's, world!
print(message.replace("World", "Python"))  # Output: Hello's, Python!
print(message.split(","))  # Output: ["Hello's", " World!"]
print(message.strip())  # Output: Hello's, World! (removes leading and trailing whitespace)
print(message.startswith("Hello"))  # Output: True
print(message.endswith("!"))  # Output: True
print(message.find("World"))  # Output: 7 (index of the first occurrence of "World")
print(message.count("o"))  # Output: 2 (number of occurrences of "o")
print(message.isalpha())  # Output: False (contains non-alphabetic characters)
print(message.isdigit())  # Output: False (contains non-digit characters)
print(message.isalnum())  # Output: False (contains non-alphanumeric characters)
print(message.islower())  # Output: False (contains uppercase characters)
print(message.isupper())  # Output: False (contains lowercase characters)
print(message.isspace())  # Output: False (contains non-whitespace characters)
print(message.title())  # Output: Hello's, World! (capitalizes the first letter of each word)


greeting = "Hello"
name = "Ankur"
greeting_message = greeting + ", " + name + ". Welcome!"
greeting_message_2= '{}, {}. Welcome!'.format(greeting, name)
greeting_message_3 = f"{greeting}, {name}. Welcome!"
print(greeting_message)
print(greeting_message_2)
print(greeting_message_3)