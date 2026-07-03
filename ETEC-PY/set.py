#set don't has index and duplicate value
myset = {"Alice","Vichea","Veasna","Mony"}
print(myset)

myset.add("Both")
print(myset)
myset.remove("Alice")
print(myset)


#set in list
num = [
    {10,20,30,40},
    {50,60,70,80},
    {90,100,110,120}
]
for i in num:
    print(i)

#set in tuple
num = (
    {10,20,30,40},
    {50,60,70,80},
    {90,100,110,120}
)
for i in num:
    print(i)