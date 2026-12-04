from pathlib import Path
folder = Path("StudentData")
folder.mkdir(exist_ok= True)
file_path = folder / "student.txt"
file_path.write_text("Name: Onkar \nCourse: Python \nDay: 33 \nGoal: Python Developer")

print("Student file created successfully!")