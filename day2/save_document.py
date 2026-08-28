import json

document = {
    "title": "Employee Leave Policy",
    "source": "leave_policy.pdf",
    "page": 4,
    "content": "Employees receive 20 days of annual leave."
}

with open("document.json", "w", encoding="utf-8") as file:
    json.dump(document, file, indent=2)

print("Document saved.")