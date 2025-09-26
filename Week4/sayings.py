def main():
    hello("world")
    goodbye("world")


def hello(name):
    print(f"hello, {name}")


def goodbye(name):
    print(f"goodbye, {name}")


# if we call main() directly here then everytime we call this module, main will 运行

if __name__ == "__main__":
    main()

print(__name__)
# __name__ is a special variable, 只有单独运行sayings这个文件时， 这个变量才会被python自动设为__main__,进而运行main()
