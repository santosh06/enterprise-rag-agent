import json

with open("document.json", "r", encoding="utf-8") as file:
    document = json.load(file)

print(document["title"])
print(document["content"])