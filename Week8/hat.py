# class methods
# @classmethod : have no access to self
import random


class Hat:
    # class variable
    houses = ["Gryffindor", "Hufflepuff", "Ravenclaw", "Slytherin"]

    # @classmethod: there is no object, using class as a container
    @classmethod
    def sort(cls, name):
        print(name, "is in", random.choice(cls.houses))


# hat = Hat()  # 我们并不需要创建很多个object， 所以可以使用@classmethod
Hat.sort("Harry")  # directly accessing the class
