import requests
import sys
import json

if len(sys.argv) != 2:
    sys.exit()

response = requests.get("https://itunes.apple.com/search?entity=song&limit=50&term=" + sys.argv[1])
# print(response.json())
# request library will convert JSON to a python dictionary
# print(json.dumps(response.json(), indent=2))  # indent 每个层次缩进2格
# print in nice format

o = response.json()
for result in o["results"]:
    print(result["trackName"], result["artistName"])
