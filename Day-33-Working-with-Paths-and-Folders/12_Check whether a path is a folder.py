import os
file_path = "StudentData/student.txt"
if os.path.isfile(file_path):
    print("This is a file!")
else:
    print("This is not a file!")