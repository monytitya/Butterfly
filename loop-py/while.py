i = 1
while i <= 10:
    print("Hello ETEC",i)
    i += 1

fruit = ["Apple", "Banana", "Mango", "Orange", "Pineaplle"]
i = 1
while i < 6:
    print("My fevorite fruit:", i)
    i +=1
    
#while with if conditon
i = 1
while i <= 10:
    if i % 2 == 0:
        print(i, "even number")
    else:
        print(i, "odd number")
    i += 1

#break while
i = 1
while True:
    if i == 5:
        break 
    print("Hello ETEC",i)
    i += 1

#continue while
i = 0

while i < 5:
    i += 1
    if i == 3:
        continue
    print(i)


