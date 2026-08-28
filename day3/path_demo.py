from pathlib import Path

current_directory = Path.cwd()

print("Current directory:")
print(current_directory)

print("\nDirectory contents:")

for item in current_directory.iterdir():
    print(item)