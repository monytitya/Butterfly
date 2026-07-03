#loop has 4 type
#1.for loop
#2.while loop
#3.nested loop
#4.break

#1 for loop with range

for i in range(1,6):
    print("Hello ETEC",i)

#for loop with range function

num = int(input("Enter number:"))
for i in range(1,11):
    print(num,"x",i,"=",num * i)

#for loop with list

fruit = ["Apple", "Banana", "Mango", "Orange", "Pineapple"]
for i in fruit:
    print("I like fruit:",[i])

#while loop

i = 1
while i < 6:
    print("Sending a message",i)
    i += 1 #break

for i in range(1,4):
    for j in range(1,4):
        print(i,j)
