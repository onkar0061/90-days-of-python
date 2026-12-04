from pathlib import Path
try:
    file_path = Path("StudentData/student.txt")
    student_details = file_path.read_text()
    print(student_details)
except FileNotFoundError:
    print("File does not exist!")