from pathlib import Path
file_path = Path("StudentData/student.txt")
if file_path.is_file():
    print("This is a file!")
else:
    print("This is not a file!")