for i in range(6): #start
    print("Hello ETEC",i)

for i in range(1,6): #start,stop
    print("Hello etec",i)

for i in range(1,6,2): #start,stop,step
    print("Hello ETEC",i)

#list
stu_name = ["vichea","mony","Isak","Daveth","Both"]
for stu_name in stu_name:
    print("Hello Mrr.",stu_name)

#
number = int(input("Enter number:"))
for i in range(1,11):
    print(number,"x",i,"=",number * i)

#loop for with index(enumerate)
name = ["A","B","C","D"]
for index,name in enumerate(name):
    print(index,name)

#for loop count down
for i in range(10, 0, -1):
    print(i)
    print("Happy New Year! 🥳")

#for loop with if condition
for i in range(1, 11):
    if i % 2 == 0:
        print(i, "is even")
    elif i % 2 == 1:
        print(i, "is odd")
        
#else with for loop
for i in range(1, 6):
    print(i)
else:
    print("Loop finished")

#continue with for loop
for i in range(1, 6):
    if i ==3:
        continue
    print(i)

#break in for loop
for i in range(1, 10):
    if i == 5:
        break #stop the loop
    print(i)

