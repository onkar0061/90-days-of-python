from pathlib import Path

path = Path("PythonPractice")

if path.exists() and path.is_dir():
    print("This is a folder")
elif path.exists() and path.is_file():
    print("This is a file")
else:
    print("Path does not exist")