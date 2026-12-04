from pathlib import Path

file_path = Path("Day33Notes/python_notes.txt")
new_file_path = Path("Day33Notes/notes.txt")
file_path.rename(new_file_path)
if new_file_path.exists() and new_file_path.is_file():
    print("File renamed successfully!")
else:
    print("File not found!")
