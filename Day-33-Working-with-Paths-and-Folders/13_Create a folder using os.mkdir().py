import os
folder_name = "MYPythonFiles"
if not os.path.exists(folder_name):
    os.mkdir(folder_name)
    print("Folder Created successfully!")
    
else:
    print("Folder already exists!")
    
