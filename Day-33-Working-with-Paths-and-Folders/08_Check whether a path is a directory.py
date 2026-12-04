from pathlib import Path
folder_path = Path("PythonPractice")
if folder_path.is_dir():
    print("PythonPractice folder exists!")
else:
    print("This is not a folder!")