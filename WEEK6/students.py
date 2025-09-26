with open("names.csv") as file:
    for line in file:
        name, house = line.rstrip().split(",")
        print(f"{name} is in {house}")

'''
# how to sort
students = []
with open("names.csv") as file:
    for line in file:
        name, house = line.rstrip().split(",")
        students.append(f"{name} is in {house}")

for student in sorted(students):
    print(student)
'''

# better
students = []
with open("names.csv") as file:
    for line in file:
        name, house = line.rstrip().split(",")
        student = {"name": name, "house": house}
        students.append(student)

# 我们希望能够在sort list of dict 的时候指定一个list中元素的key用于sort


def get_name(student):
    return student["name"]


def get_house(student):
    return student["house"]


for student in sorted(students, key=get_name, reverse=True):
    print(f"{student['name']} is in {student['house']}")
    # outside is double quote, so inside we use single quote


# lambda function —— a function has no name for one-time use 匿名函数

for student in sorted(students, key=lambda student: student["name"]):
    # student is the name we give to parameter in students
    print(f"{student['name']} is in {student['house']}")

