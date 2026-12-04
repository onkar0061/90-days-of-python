from pathlib import Path
folder = Path("PythonPractice")
for item in folder.iterdir():
    print(item)