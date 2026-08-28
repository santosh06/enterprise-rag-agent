from loaders.pdf_loader import load_pdf


file_path = "day3/documents/leave_policy.pdf"

documents = load_pdf(file_path)

print("Number of pages:", len(documents))

for document in documents:
    print("\n--- DOCUMENT ---")

    print("Content:")
    print(document.content)

    print("\nMetadata:")
    print(document.metadata)