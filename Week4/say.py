import cowsay   # a package is a third-party library which can be installed by pip
# check https://pypi.org/  for more packages
import sys

if len(sys.argv) == 2:
    cowsay.("hello, " + sys.argv[1])
