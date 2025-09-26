class Cat:
    MEOWS = 3  # keep what we want as a constant in class

    def meow(self):
        for _ in range(Cat.MEOWS):
            print("meow")


cat = Cat()
cat.meow()
