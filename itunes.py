import json
import requests
import sys

if len(sys.argv) != 2:
    sys.exit("How to use: python itunes.py \"search term\" you idiot")

response = requests.get("https://itunes.apple.com/search?entity=song&limit=50&term=" +sys.argv[1])

o = response.json()

names = []
for result in o["results"]:
    names.append(result["trackName"])

for name in sorted(names):
    print(name) 