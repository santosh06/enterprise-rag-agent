from loaders.directory_loader import load_directory


documents = load_directory("day3/documents")

print("\n" + "=" * 60)
print(f"TOTAL DOCUMENTS LOADED: {len(documents)}")
print("=" * 60)


for index, document in enumerate(documents, start=1):

    print(f"\n--- DOCUMENT {index} ---")

    print("\nContent:")
    print(document.content)

    print("\nMetadata:")
    print(document.metadata)

    print("\n" + "=" * 60)
print("SOURCES LOADED")
print("=" * 60)

for document in documents:
    print(
        f"Source: {document.metadata['source']} | "
        f"Type: {document.metadata['file_type']} | "
        f"Page: {document.metadata['page']}"
    )