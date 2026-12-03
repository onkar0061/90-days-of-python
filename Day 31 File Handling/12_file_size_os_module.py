import os

if os.path.exists("student1.txt"):
    print(f"File exists and its size is:{os.path.getsize('student1.txt')}")
else:
    print("file does not exist")