from pathlib import Path
file_name = input("Enter file name: ")
file_path = Path(file_name)
if not file_path.is_file():
    print("File does not exist or path is not a file!")
else:
    try:
        with open(file_path,"r", encoding="utf-8") as file:
            content = file.read()
    except FileNotFoundError:
        print("File not found!")
    except PermissionError:
        print("No permission to access the file!")
    except UnicodeDecodeError:
        print("Unable to decode file content!")
    except OSError:
        print("Other operating-system-related file errors")
    else:
        print("\n========== STUDENT INFORMATION ==========")
        print("Student information: ", content)
        print("=========================================")
        print("Student file read successfully!")
    finally:
        print("File operation completed!")