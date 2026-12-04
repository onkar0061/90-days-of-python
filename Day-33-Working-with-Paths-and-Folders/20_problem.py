from pathlib  import Path
folder = Path("Day33Notes")
folder.mkdir(exist_ok=True)
file_path= folder / "notes.txt"
file_path.touch()
if folder.exists( ) and folder.is_dir():
    print("Folder Exists")
else:
        print("Folder does not exist")
if file_path.exists() and file_path.is_file():
    print("File Exists")
else:
    print("File does not exist")