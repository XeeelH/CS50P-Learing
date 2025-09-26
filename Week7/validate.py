import re
# for regular expression(a pattern)——regex

email = input("What's your email? ").strip()

# re.search(pattern, string, flags=0) search pattern in string
if re.search(r"^[a-zA-Z0-9_]+@[a-zA-Z0-9_]+\.(com|edu)$", email):
    # 检测方式是有限状态机
    # r —— raw string , pass in exactly what it is
    # \ escape character
    # . any character except a newline
    # * 0 or more repetitions (..* == .+)
    # + 1 or more repetitions
    # ? 0 or 1 repetition
    # {m} m repetitions
    # {m, n} m-n repetitions
    # ^ matches the start of the string
    # $ matches the end of the string
    # or just before the newline at the end of the string
    # [] set of characters(accept only these characters)
    # [^] complementing the set(不能match这些）
    # A|B either A or B
    # (···) a group
    # (?:···) non-capturing version
    print("Valid")
else:
    print("Invalid")

# built-in
if re.search(r"^\w+@\w+\.edu$", email):
    # \d decimal digit
    # \D not a decimal digit
    # \s whitespace characters
    # \S not a whitespace character
    # \w word character···as well as numbers and the underscore
    # \W not a word character
    print("Valid")
else:
    print("Invalid")

# flag
# built-in
# re.IGNORECASE 忽略大小写差别
# re.MULTILINE
# re.DOTALL
if re.search(r"^\w+@\w+\.edu$", email, re.IGNORECASE):
    print("Valid")
else:
    print("Invalid")

# allow subdomain eg.@cs50.harvard.edu
if re.search(r"^\w+@(\w+\.)?\w+\.edu$", email, re.IGNORECASE):
    # ? make something optional
    print("Valid")
else:
    print("Invalid")

# re.match(pattern, string, flag=0) 自动match从pattern位置的start开始匹配（不用^符号）
# re.fullmatch(pattern, string, flag=0) （可省略^与$）



