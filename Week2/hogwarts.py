# a list
students = ["Hermione", "Harry", "Ron", "Draco"]

for student in students:
    print(student)

# len()——length
for i in range(len(students)):
    print(i + 1, students[i])
# i 从0开始

houses = ["Gryffindor", "Gryffindor", "Gryffindor", "Slytherin"]

# dict —— dictionary    left:key(as index)     right:value
students_dic = {
    "Hermione": "Gryffindor",
    "Harry": "Gryffindor",
    "Ron": "Gryffindor",
    "Draco": "Slytherin",  # 有无逗号都行
}
print(students_dic["Hermione"])

for student_key in students_dic:
    print(student_key)
    # 会输出key值，因为是在key上进行loop的迭代
    print(students_dic[student_key])

# 如果想要联系更多信息
# a list of dictionary
students_ = [
    {"name": "Hermione", "house": "Gryffindor", "patronus": "Otter"},
    {"name": "Harry", "house": "Gryffindor", "patronus": "Stag"},
    {"name": "Draco", "house": "Slytherin", "patronus": None},
]
# None the absence of value
# list []
# dict {}

for student_ in students_:
    print(student_, student_["name"], student_["house"], student_["patronus"], sep=",")
    # 这里的student_是list的各个dict
