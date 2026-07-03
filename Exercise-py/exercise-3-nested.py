#nested loop
for i in range(1,4):
    for j in range(1,4):
        print(i,j)

for i in range(1, 4):
    for j in range(1, i+1):
        print("*", end="")
    print()

for i in range(1,5):
    for j in range(1, i+1):
        print(j, end="")
    print()

for i in range(1, 5): #outer loop(row)
    for j in range(i): #inner loop(column)
        print(i, end="")
    print()             #move to new line

for i in range(10, 1, -2):
    print(i)

for i in range(10, 0, -3):
    print(i)

for i in range(5, -1, -1):
    print(i)

for i in range(1, 4):
    for j in range(2):
        print(i, end="")
    print()
