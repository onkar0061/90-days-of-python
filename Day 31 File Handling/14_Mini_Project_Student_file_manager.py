import os

while True:
    print("===== STUDENT FILE MANAGER =====")
    print(
        "1. Create student File \n2. Add Student Details \n3. View Student Details \n4. Check File Exists \n5. Exit"
    )
    try:
        choice = int(input("Enter Your choice "))
    except ValueError:
        print("Enter valid choice")
        continue

    if choice == 5:
        print("Goodbye!")
        break

    elif choice == 1:
        with open("Students.txt", "w") as file:
            pass
        print("File Created Succesfully!") 

    elif choice == 2:
        name = input("Enter Student Name: ")
        while True:
            try:
                age = int(input("Enter student Age:  "))
                if age > 0:
                    break
                else:
                    print("Age must be greater than zero!")
            except ValueError:
                print("Enter Valid age")

        with open("Students.txt", "a") as file:
            file.write(f"Name: {name}\nAge: {age}\n\n")
            print("Student details added successfully!")

    elif choice == 3:
        if os.path.exists("Students.txt"):
            with open("Students.txt", "r") as file:
                content = file.read()
                print(content)
        else:
            print("Student file not found!")

    elif choice == 4:
        if os.path.exists("Students.txt"):
            print("Student file exists!")
        else:
            print("Student file does not exist!")
    else:
        print("Invalid choice! Please try again.")
