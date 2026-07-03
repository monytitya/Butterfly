#Array or list

#list index work from 0-10  
# number = [10,20,30,40,50,10]
# print(number[3],'',number[2])
# print(number)

#nestested list
# number1 = [
#     [10, 20, 30, 40],
#     [50, 60, 70, 80],
#     [90, 100, 110, 120]
#     ]
# print(number1[1][1])
# for i in number1:
#     for j in i:
#         print(j, end=' ')
#     print()

num = [10,20,30,40,50]
sum =  0
for i in num:
    print(i,"+", end=" ")
    sum +=i
print("\b\b=", sum)