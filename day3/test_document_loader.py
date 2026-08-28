from loaders.document_loader import load_document


files = [
    "day3/documents/leave_policy.txt",
    "day3/documents/leave_policy.pdf"
]


for file_path in files:
    print("\n" + "=" * 50)

    print("Loading:")
    print(file_path)

    documents = load_document(file_path)

    print(f"\nDocuments created: {len(documents)}")

    for document in documents:
        print("\nContent:")
        print(document.content)

        print("\nMetadata:")
        print(document.metadata)