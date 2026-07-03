tuple_name = ("vichea","mony","veasna")
nested_tuple = (("vichea","mony","veasna"),("vichea","mony","veasna"))
print(tuple_name[0])
print(tuple_name[1])
print(tuple_name[2])
print(nested_tuple[0][0])
print(nested_tuple[0][1])
print(nested_tuple[0][2])
# print(nested_tuple[1][0])
# print(nested_tuple[1][1])
# print(nested_tuple[1][2])

#nested tuple 
num = (
    (10,20,30,40),
    (50,60,70,80),
    (90,100,110,120)
)
print(num[2][1])
print(num[0][2])


num2 = (10,20,30,40,50,60,70,80,90,100)
print(num2.index(50))

test = ("vichea","mony","veasna","vichea","mony")
print(test.count("mony")) # count សម្រាប់ចំនួនក្នុងlist
print(test.index("veasna"))
print(len(test)) #len សម្រាប់ចំនួនitem
