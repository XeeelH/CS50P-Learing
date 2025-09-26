import random  # import a library(everything from this module)

#  from random import choice  #  so when calling random.choice, we can just use "choice" rather than random.choice

'''
具体地引用一个模块可以避免我们自己的程序在函数命名或变量命名上与这个模块里的内容发生冲突
'''

coin = random.choice(["heads", "tails"])  # 50%：50%
# random.choice(seq) seq——sequence
print(coin)

# random.randint(a, b) 随机得到[a,b]区间内的int数
number = random.randint(1, 10)
print(number)

# random.shuffle(x) x是一个list，shuffle是将这个list里的元素随机打乱
cards = ["jack", "queen", "king"]
random.shuffle(cards)
for card in cards:
    print(card)
