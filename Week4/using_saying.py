import sys
from sayings import hello  # go to sayings.py to find hello
# __name__ 此时是module的名字，即sayings

if len(sys.argv) == 2:
    hello(sys.argv[1])

