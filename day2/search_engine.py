documents = [
    {
        "title": "Leave Policy",
        "content": "Employees receive 20 days of annual leave."
    },
    {
        "title": "Travel Policy",
        "content": "Employees can claim travel expenses."
    },
    {
        "title": "Work From Home Policy",
        "content": "Employees can work remotely two days per week."
    }
]


query = input("Enter search term: ")
matching_documents = 0

for document in documents:
    if query.lower() in document["content"].lower():
        matching_documents += 1
        print("\nFound:")
        print(document["title"])
        print(document["content"])

print(f"\nFound {matching_documents} matching documents")