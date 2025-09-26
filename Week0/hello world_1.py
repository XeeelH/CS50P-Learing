# for 注释
name = input("What is your name?")
'''
这也是注释
多行
'''
print("hello,")
print(name)
# print(*object, sep=' ', end='\n') print默认换行，且默认不同parameter间分隔符sep为一个空格，我们可以override这些默认参数default value
print("hello,"+name)
# 这样写时，print内相当只有一个str，所以hello后面需要我们自己空格（if you need）
print("hello, ", end="")
print(name)
# 我们override end使它什么都不是，不自动换行
print("hello,", name, sep="???")
# override 分隔符
'''
parameter:
positional parameter : "hello," name print的顺序和位置有关
named parameter : sep,end
'''

# it is good _step1

# a corner case
# how to print "
print("hello,\"friend\"") # escaping
print('hello,"friend"')
# \ is an escape charactor

# to form a to do list _step2

# about string —— str

# remove whitespace from str 实际上是去除string左右两边的空格，不去除中间的空格
# 存在 L strip 和 R strip
name = name.strip()

# Capitalize user's name 大写字符串首字母
name = name.capitalize()

# 像标题or姓名 可以将每个单词的首字母大写
name = name.title()

# together 从左到右依次进行
name = name.strip().title()
'''更紧凑的方式
name = input("What is your name?").strip().title()
'''

# Split user's name
first, last = name.split(" ")
# 空格相隔则split
name = first

# a format sting —— F string
print(f"hello,{name}")

# by using 注释 _step3

# interactive mode 在终端运行python可以实时运行得到每一行代码的结果反馈

# making our own function
# def —— define
def hello(to="world"):
    print("hello,", to)
# "world"为default value
# function's def 一定要在用之前就要定义，所以不能直接把它放在最后
# 函数可以产生side effect，
# eg . print\change global(when changing,have to state"global")...
'''
solve:

def main():

def hello():

main()

to better organize

scope:在一个函数里定义的变量只存在于这个函数中，需要通过传递才能在别的函数中使用
'''

hello(name)
hello()


