student = {
    "name": "S.vichea",
    "age" : 22,
    "grand" : "A",
    "Score" : 89
}
student["address"]="pp"
for key, val in student.items():
    print(key, ":", val)

#nested dictionary
student = {
    "1":{"name": "S.Vichea", "age": 22, "gender":"male","height": 1.70},
    "2":{"name": "But chrisna", "age": 22, "gender":"male","height": 1.70},
    "3":{"name": "Mony", "age": 22, "gender":"male","height": 1.70},
}
for key, val in student.items():
    print(key, ":", val)
