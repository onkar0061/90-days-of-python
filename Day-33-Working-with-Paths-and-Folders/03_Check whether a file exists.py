from pathlib import Path
file_path = Path("notes.txt")
if file_path.exists():
    print("File exists!")
else:
    print("File does not exist!")