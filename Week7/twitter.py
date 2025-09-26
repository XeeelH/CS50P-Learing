import re

url = input("UPL: ").strip()
print(url) # https://twitter.com/davidjmalan

username = url.replace("https://twitter.com/", "")
print(f"Username: {username}")

username = url.removeprefix("https://twitter.com/")
print(f"Username: {username}")

# re.sub(pattern, repl, string, count=0, flags=0)
# replace pattern in string with repl for count times
username = re.sub(r"^(https?://)?(www\.)?twitter\.com/", "", url)
print(f"Username: {username}")

matches = re.search(r"^https?://(www\.)?twitter\.com/(.+)$", url, re.IGNORECASE)
if matches:
    print("Username:", matches.group(2)) # group(1)是www.

matches = re.search(r"^https?://(?:www\.)?twitter\.com/([a-z0-9_]+)$", url, re.IGNORECASE)
# (?:····) non-capturing
if matches:
        print("Username:", matches.group(1))  # group(1)是(.+)
