i = 0
while i < 3:
    print("meow")
    i += 1
# Python 没有 i++ --这样的语法

for i in [0, 1, 2]:
    print("meow")
# [0, 1, 2] is a list

for i in range(3):
    print("meow")
# i 的取值一定小于 3
# range 允许很大的数字

for _ in range(3):
    print("meow")
# 先前的 i 只被用于循环条件，我们并不在意它的名字，所以可以省略掉（优化

print("meow" * 3)
# 但这是三个meow连起来
print("meow\n" * 3)
# 这样最后会多一个换行，因为print自己也会换行
# 进一步优化：
print("meow\n" * 3, end="")

# 当你希望从用户那里得到符合 expectation的input时，可以induce a infinite loop
while True:
    n = int(input("What's n? "))
    if n > 0:
        break

for _ in range(n):
    print("meow")


def main():
    number = get_number()
    meow(number)


def get_number():
    while True:
        n = int(input("What's n? "))
        if n > 0:
            return n
            # 可以直接return

def meow(n):
    for _ in range(n):
        print("meow")

