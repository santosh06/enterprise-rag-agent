def process_document(document: dict) -> dict:
    document["content"] = document["content"].strip().lower()

    return document


document = {
    "title": "Leave Policy",
    "source": "leave_policy.pdf",
    "page": 4,
    "content": "   Employees receive 20 days of annual leave.   "
}

processed = process_document(document)

print(processed)