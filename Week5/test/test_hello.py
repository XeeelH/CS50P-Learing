from hello import hello


def test_argument():
    assert hello("David") == "hello, David"


def test_default():
    assert hello() == "hello, world"

# __init__.py can tell python to treat the fold as a package
# can run "pytest folderName"