#HM2
def sum_odd(n):
    total = 0
    for i in range(1, n + 1, 2):
        total += i
    return total

n = int(input("Enter the odd number:"))
print("Sum of odd numbers = ", sum_odd(n))

#HM3 while loop
def show_numbers(n):
    i = 1
    while i <= n:
        print(i)
        i += 1

n = int(input("Enter N: "))
show_numbers(n)