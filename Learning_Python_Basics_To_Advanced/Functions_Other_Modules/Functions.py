print("Learning functions in python")

def hello_func1():
    print("Hello Function1!")

hello_func1()

def hello_func2():
    return "Hello Function2!"

print(hello_func2().upper())

#Passing arguments to the function
def addition(x,y):
    return x+y

print(f"The addition of two number is {addition(2,3)}")

#Arguments with default values and default values will should be in the end
def greetings(message,name="Ankur"):
    return message + " "+ name

print(greetings("Hello", "Isha"))
print(greetings("Hello"))

#Introduction the *args and **kwargs
def student_info(*args, **kwargs):
    print(args) # tuple
    print(kwargs) # dictonaries

student_info('Math', 'Art', name="Ankur", age=23)

courses=['Math', 'Art']
info={'name':'Ankur', "age":22}

student_info(courses,info)
print()
print("Printing values with the * and ** for packing")
student_info(*courses, **info)