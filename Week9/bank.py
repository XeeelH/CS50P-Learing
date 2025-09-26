balance = 0  # global variable is unchangeable


def main():
    print("Balance:", balance)
    deposit(100)
    withdraw(50)
    print("Balance:", balance)


def deposit(n):
    global balance  # clue for python 因为外部的global variable对于这个函数不是local variable
    balance += n


def withdraw(n):
    global balance
    balance -= n


if __name__ == "__main__":
    main()
