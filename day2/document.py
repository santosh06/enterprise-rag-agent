documents = [
    {
        "title": "Employee Leave Policy",
        "source": "leave_policy.pdf",
        "page": 4,
        "department": "HR"
    },
    {
        "title": "Travel Policy",
        "source": "travel_policy.pdf",
        "page": 8,
        "department": "HR"
    },
    {
        "title": "Work From Home Policy",
        "source": "wfh_policy.pdf",
        "page": 2,
        "department": "HR"
    }
]

for document in documents:
    print(document["title"])