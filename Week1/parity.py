# modula caculator-% 取余remainder
def main():
    x = int(input("What's x? "))
    if is_even(x):
        # calling function as a boolean expression
        # cz:is_even return bool
        print("Even")
    else:
        print("Odd")

# even 偶数


def is_even(n):
    if n % 2 == 0:
        return True
    else:
        return False


'''
easier way:
 return True if n %2 == 0 else False

better:
 return (n % 2 == 0) 这个式子本身就会产生True/False值
'''


main()

