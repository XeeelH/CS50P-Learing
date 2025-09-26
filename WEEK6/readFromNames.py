# read from file
with open("names.txt", "r") as file:
    lines = file.readlines()

for line in lines:
    print("hello,", line.rstrip())
    # strip文件里每行末尾的\n


# 更优雅的print方式
with open("names.txt", "r") as file:
    for line in file:
        print("hello,", line.rstrip())


# how to sort
names = []  # list
with open("names.txt") as file:
    for line in file:
        names.append(line.rstrip())

for name in sorted(names):
    print(f"hello, {name}")

# more easily
with open("names.txt") as file:
    for line in sorted(file):  # 不会改变file
        print(f"hello,", line.rstrip())
# sorted(iterable, /, *, key=None, reverse=False)
