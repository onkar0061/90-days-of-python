import os
if os.path.exists("student1.txt"):
    os.remove("student1.txt")
    print("File Deleted Succesfully!")
else:
    print("File does Not Exist")