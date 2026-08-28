from loaders.txt_loader import load_txt


file_path = "day3/documents/leave_policy.txt"

document = load_txt(file_path)

print("Content:")
print(document.content)

print("\nMetadata:")
print(document.metadata)