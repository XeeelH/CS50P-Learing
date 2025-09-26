try:
    x = int(input("What's x? "))
    print(f"x is {x}")
except ValueError:
    print("x si not an integer")
'''
如果得到的输入不是可以转化为int的str，如"cat"，raise ValueError
'''
# we want to handle errors for users
# try - a statement
# except
# 缩进很重要！！！！

# 处在try里的语句，即可能报出except的语句要尽量少！
try:
    x = int(input("What's x? "))
except ValueError:
    print("x si not an integer")


print(f"x is {x}")
'''
如果输入的str不能转变为int，如此会报错NameError
因为int没有转化出正确的值，所以x在try语句里并没有得到值，所以x没有被defined
'''

try:
    x = int(input("What's x? "))
except ValueError:
    print("x si not an integer")
else:  # 如果try运行正确，没有except要handle，就进行else
    print(f"x is {x}")

while True:
    try:
        x = int(input("What's x? "))
    except ValueError:
        print("x si not an integer")
    else:
        break  # 直到得到正确的值，就break loop，
        # x此时一定是有值的，所以可以把print x 放在循环外面

print(f"x is {x}")

while True:
    try:
        x = int(input("What's x? "))
        break # 运行成功就能够成功进行到这一句，所以可以break loop
    except ValueError:
        print("x si not an integer")

print(f"x is {x}")


def main():
    n = get_int()
    print(f"x is {n}")


def get_int():
    while True:
        try:
            n = int(input("What's n? "))  # 也可以 return int(input("What's n? ")) 使代码更短
        except ValueError:
            print("x si not an integer")
        else:
            return n
            # return is stronger than break: break loop and return value



# we hope n be together
def main_():
    m = get_int_("What's m? ")
    print(f"x is {m}")


def get_int_(prompt):
    while True:
        try:
            return int(input(prompt))  # more dynamic
        except ValueError:
            pass  # 这样就不会prompt任何事, user不会知道发生了什么
            # pass - ignore error

#  raise

