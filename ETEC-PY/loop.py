#loop រង្វិលជុំ​ ដំណើរការម្ដងហើយៗទៀត
#for loop with range

for i in range(10):
    print("Hello ETEC",i)

num = int(input("Enter number:"))
for i in range(1,11):  #(start,stop,step):
    print(num,"x",i,"=",num * i)

#for loop with list
fruit = ["Apple","Banana","Mango","Orange","Pineapple"]
for i in fruit:
    print("I want to eat",i)

#while loop
i = 1  #start
while i <= 10:  #stop or condition
    print("Hello ETEC",i)
    i += 1  #step

#while loop with list
fruit = ["Apple","Banana","Mango","Orange","Pineapple"]
i = 0
while i <6:
    print("I want to eat",i)
    i += 1


