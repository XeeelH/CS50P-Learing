x = float(input("What's x? "))
y = float(input("What's y? "))
z = x + y
# 得到的结果是string相连，而不是数字相加，input得到的永远是string

# z = int(x) + int(y)
# k = float(x) + float(y)
# 可以将string形式的数字转化为我们计划输入的数字

z = round(x + y)
# round(number[, ndigits]) 只能输入一个number
# []表示optional,其中的ndigits表示保留到几位小数（精度）
# 如果不填写[]中数字，则默认round to the nearest integer

k = x / y
# 小数部分是存在精度限制的，但对于python，int型值无上界
k = round(k, 2)
# 保留两位小数


'''
z 有些不必要,因为只用了一次
x = int(input("What's x? "))
y = int(input("What's y? "))
print(x + y)

我们需要有一个良好的代码风格 simple！readable！
'''

# 使数字呈现一定格式 如1,000,000
print(f"{z:,}")

# how many digit you want to quit 保留两位小数
print(f"{k:.2f}")

print(z)

print(k)

def main():
    m = int(input("What's m? "))
    print("m squared is", square(m))

def square(n):
    return n * n
# return n ** 2 **为幂运算符
# return pow(n,2) 2为指数

main()

