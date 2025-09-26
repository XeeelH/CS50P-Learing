# OOP Object-Oriented Programming
class Student:  # a new data type
    #  methods
    def __init__(self, name, house):  # initialize context of objects
        if not name:
            raise ValueError("Missing name")
        # if house not in ["Gryffindor", "Hufflepuff", "Ravenclaw", "Slytherin"]:
            # raise ValueError("Invalid house")  # we can have more control
        self.name = name
        self.house = house  # it will call the setter too
        # the "house" is the setter function, not the instance variable(_house)

    def __str__(self):  # when call object like a string ,do this function
        return f"{self.name} from {self.house}"

    # to prevent user change value without validation we want
    # Getter: get some attributes
    @property
    def house(self):
        # however we can't have instance variable house and function house
        # at the same time, because they will collide
        return self._house
        # it is an honor system, prefix like '_' or '__' means "please don't touch it"

    # Setter: set some values
    @house.setter
    def house(self, house):
        if house not in ["Gryffindor", "Hufflepuff", "Ravenclaw", "Slytherin"]:
            raise ValueError("Invalid house")
        self._house = house
    # when programming like "student.house = " it will call the setter function
    # instead of allowing accessing attribute directly

    @classmethod
    def get(cls):
        name = input("Name: ")
        house = input("House: ")
        return cls(name, house)


def main():
    student = Student.get()
    # student = get_student0()  # student is a tuple
    # student = get_student1()
    # student = get_student()
    # print(f"{student[0]} from {student[1]}")
    # difference: list's element can be changed, but tuple is immutable
    # tuple 可以避免数据被改变 不支持item assignment
    #print(f"{student['name']} from {student['house']}")
    #print(f"{student.name} from {student.house}")
    print(student)


'''
def get_student0():
    name = input("Name: ")
    house = input("House: ")
    return name, house  # tuple 元组 - one tuple with 2 elements (name, house) is ok
'''

'''
def get_student1():
    name = input("Name: ")
    house = input("House: ")
    return {"name": name, "house": house}
'''

'''
def get_student():
    student = Student()  # create an object: an instance of class
    student.name = input("Name: ")
    student.house = input("House: ")
    return student
'''

'''
def get_student():
    name = input("Name: ")
    house = input("House: ")
    try:
        return Student(name, house)  # allow to check whether valid
    except ValueError:
        ...
'''


if __name__ == "__main__":
    main()
