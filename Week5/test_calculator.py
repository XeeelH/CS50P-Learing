import pytest

from caculator import square


def main():
    test_square2()


'''
def test_square():
    if square(2) != 4:
        print("2 squared was not 4")
    if square(3) != 9:
        print("3 squared was not 9")  # test several cases in case of corner cases
# more tests to cover the bases
'''

'''
we can see the test code is already more than the original code
we want less code to avoid mistakes
so we can use "assert"
'''


def test_square1():
    try:
        assert square(0) == 0
    except AssertionError:
        print("0 squared was not 0")
    try:
        assert square(-2) == 4
    except AssertionError:
        print("-2 squared was not 4")
    try:
        assert square(3) == 9  # not true then raise AssertionError
    except AssertionError:
        print("3 squared was not 9")
    # we have more code now, but doing try and except can be more user-friendly


# we can use a third-party library —— pytest
# unit test is to test functions we have written
# run pytest file.name


def test_square2():
    assert square(2) == 4
    assert square(3) == 9
    assert square(-2) == 4
    assert square(-3) == 9
    assert square(0) == 0

# further improvement :


def test_postive():
    assert square(2) == 4
    assert square(3) == 9


def test_negative():
    assert square(-2) == 4
    assert square(-3) == 9


def test_zero():
    assert square(0) == 0


def test_str():
    with pytest.raises(TypeError):
        square("cat")

# pytest will conduct all those test function
# even without calling these functions in main
# ".FFF." ： "."means succeed, "F"means fail

if __name__ == "__main__":
    main()
