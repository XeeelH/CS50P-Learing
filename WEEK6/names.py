name = input("WHat's your name? ")


file = open("names.txt", "a")
# 不存在则创建一个这样的文件
# w是rewrite 会重写之前的内容
# a是append 紧接着前文增加
file .write(f"{name}\n")
file.close()

# sometimes forgetting close can be dangerous
# instead we can use "with" (can 自动close)

name1 = input("What's your name? ")
with open("names1.txt", "a") as file: # as 就是将前面的assign给后面的
    file.write(f"{name1}\n")

