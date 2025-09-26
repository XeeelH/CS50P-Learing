x = int(input("What's x? "))
y = int(input("what's y? "))

if x < y: # Boolean expression
    print("x is less than y")
elif x > y:
    print("x is greater than y")
else:
    print("x is equal to y")
'''
好处是可以“少问问题”，一旦一个条件成立，其它的就跳过了,faster
简单易读is good!
'''

if x < y or x > y:
    # or 或运算 如果or前运算为1，则进入这个if下的运行语句而不再比较后一个语句
    # and
    # not (即 !)
    print("x is not equal to y")
else:
    print("x is equal to y")
# could I improve the code further?
if x != y:
    print("x is not equal to y")
# 或者：
if x == y:
    print("x is equal to y")

# indentation缩进 和 colon冒号 are necessary

