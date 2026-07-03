# Ask the user for an integer
number = int(input("Enter an integer: "))

# Initialize total
total = 0

# Calculate the total of squares from 1 to number
for i in range(1, number + 1):
    total += i * i   # or i ** 2

# Print the result
print(total)