import sys

try:
    print("Hello, my name is", sys.argv[1])
except IndexError:
    print("Too few arguments")

# sys.argv is a list
# sys.argv[0] is the name of the file
# sys.argv[0]之后的list元素 is the thing we typed after
# 如果在 python name.py 之后没有输入，raise IndexError

if len(sys.argv) < 2:
    print("Too few arguments")
elif len(sys.argv) > 2:
    print("Too many arguments")
else:
    print("hello, my name is ", sys.argv[1])
# in this case if we type after "David Malan", python will view it as one string and print it without the quote

# better way:
# Check for errors
if len(sys.argv) < 2:
    sys.exit("Too few arguments")  # program exit
elif len(sys.argv) > 2:
    sys.exit("Too many arguments")
# Print name tags —— we want the real important code not to hide in else block
print("hello, my name is ", sys.argv[1])

for arg in sys.argv[1:]:  # slices is a subset of a data structure
    print("hello, my name is", arg)
# argv[1:] start from argc[1]
# argv[1: -1] -1的意思是从end的位置向前推1，即负数是从另一个方向开始操作(from the end)
