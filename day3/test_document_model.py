from document_model import Document


document = Document(
    content="Employees receive 20 days of annual leave.",
    metadata={
        "source": "leave_policy.pdf",
        "page": 4,
        "file_type": "pdf"
    }
)

print("Content:")
print(document.content)

print("\nMetadata:")
print(document.metadata)

print("\nSource:")
print(document.metadata["source"])

print("\nPage:")
print(document.metadata["page"])