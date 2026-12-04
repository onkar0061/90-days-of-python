from pathlib import Path
file_path = Path("PythonPractice/day33.txt")
if file_path.exists():
    file_path.unlink()
    print("File deleted successfully!")
else:
    print("File does not exists!")