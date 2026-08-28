import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from day3.loaders.directory_loader import load_directory
from day4.document_processor import process_documents


documents = load_directory("day3/documents")

print("=" * 60)
print(f"DOCUMENTS LOADED: {len(documents)}")
print("=" * 60)


chunks = process_documents(
    documents,
    chunk_size=160,
    chunk_overlap=80
)


print("\n" + "=" * 60)
print(f"TOTAL CHUNKS CREATED: {len(chunks)}")
print("=" * 60)


for chunk in chunks:

    print("\n" + "-" * 60)

    print(
    f"SOURCE: {chunk.metadata['source']} | "
    f"PAGE: {chunk.metadata['page']} | "
    f"CHUNK: {chunk.metadata['chunk_number']}"
)

    print(
    f"CHUNK ID: {chunk.metadata['chunk_id']}"
)

    

    print("-" * 60)

    print(chunk.content)

    chunk_ids = [
    chunk.metadata["chunk_id"]
    for chunk in chunks
]

print("\n" + "=" * 60)
print("CHUNK ID VALIDATION")
print("=" * 60)

print(f"Total chunk IDs: {len(chunk_ids)}")
print(f"Unique chunk IDs: {len(set(chunk_ids))}")

if len(chunk_ids) == len(set(chunk_ids)):
    print("SUCCESS: All chunk IDs are unique")
else:
    print("ERROR: Duplicate chunk IDs found")