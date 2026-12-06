try:
    filename = input("Enter Filename: ")
    with open(filename,"r") as file:
        content = file.read()

except FileNotFoundError:
    print("File not found!")

else: 
    print("File content: ",content)

finally:
    print("File operation completed!")