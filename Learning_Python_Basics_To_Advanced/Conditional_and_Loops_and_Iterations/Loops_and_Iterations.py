print("Learning Loops and Iterations in Python")

# Example of For Loop
for i in range(5):
    print(f"Value of i: {i}")

# Example of While Loop
count = 0
while count < 5:
    print(f"Count: {count}")
    count += 1

nums = [1, 2, 3, 4, 5]

for num in nums:
    if num==5:
        print(f"Breaking at {num}")
        break
    elif num==3:
        print(f"Skipping {num}")
        continue
    else:
        print(num)


print("Learning about break, continue and pass")
for i in range(1, 11):
    if i == 3:
        pass  # Do nothing; continue normally
    if i == 5:
        continue  # Skip the current iteration
    if i == 8:
        break  # Terminate the loop
    print(i)

print("Loop completed!")

