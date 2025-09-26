import re

name = input("What's your name? ").strip()
# matches = re.search(r"^(.+), *(.+)$", name)
# () to capture
# if matches:
if matches := re.search(r"^(.+), *(.+)$", name):
    # := assign a value and ask if(a boolean expression)
    last, first = matches.groups()
    # last = matches.group(1)
    # first = matches.group(2)
    # name = matches.group(2) + " " + matches.group(1)
    name = f"{first} {last}"
print(f"hello, {name}")
