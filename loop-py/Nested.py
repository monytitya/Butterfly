for i in range(1, 4): #outer loop
    for j in range(1, 4):
        print(i, j,)

for i in range(1, 4): #outer loop
    for j in range(1, 4): #inner loop
        print(i * j, end="")
        print()

for i in range(1, 4):
    print("*" * i)

for i in range(3, 0, -1):
    print("*" * i)