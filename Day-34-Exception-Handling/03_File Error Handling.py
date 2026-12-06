from pathlib import Path

filename = input("Enter file name: ")
file_path = Path(filename)
if not file_path.is_file():
        print("File does not exist or path is not a file!")
else: 

        try:
            with open(file_path, "r") as file:
                content = file.read()
                
        except FileNotFoundError:
            print("File not found!")
        except PermissionError:
            print("Permission denied!")
        else:
            print("File content: ", content)