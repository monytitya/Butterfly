for i in range(1,6):
    print(i)

for i in range(5):
    print("*" * i)

#while
i = 1
while i <= 5:
    print(i)
    i += 1

i = 1
while i <= 5:
    print("*" * i)
    i += 1

#nested loop
for i in range(3): #row
    for j in range(3): #column
        print("*", end="")
    print("")

#nested loop pattern
for i in range(1,2): #row
    for j in range(1,3): #column
        print(i,j)
    print("")