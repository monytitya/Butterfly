#loop through a string
for ch in "Python":
    print(ch,end=" ")

#through dectionary
data = {"name": "lazy", "age": 22, "height": 1.70}

#key
for key in data:
    print(key)

    #value
    for value in data.values():
        print(value)

    #key & value
    for key, value in data.items():
        print(key, value)