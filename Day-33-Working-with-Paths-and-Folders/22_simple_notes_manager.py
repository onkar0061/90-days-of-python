from pathlib import Path

notes_folder = Path("MyNotes")

notes_folder.mkdir(exist_ok=True)

print("================================")
print("       SIMPLE NOTES MANAGER")
print("================================")

print("Notes folder is ready!")
while True:
    print("\n========== MENU ==========")
    print("1. Add a new note")
    print("2. View all notes")
    print("3. Read a note")
    print("4. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        print("Add a new note selected")
        title = input("Enter note title: ")
        if not title:
            print("Note title cannot be empty!")
        else:
            content = input("Enter note content: ")
            note_file = notes_folder / f"{title}.txt"
            note_file.write_text(content)
            print("Note saved successfully!")

    elif choice == "2":
        print("View all notes selected")
        notes = [note for note in notes_folder.iterdir() if note.is_file()]

        if notes:
            print("\nYour Saved Notes:")
            for note in notes:
                print(note.name)
        else: 
            print("No notes found!")

    elif choice == "3":
        print("Read a note selected")
        title = input("Enter note title: ")
        note_file = notes_folder / f"{title}.txt"
        if note_file.exists() and note_file.is_file():
            content = note_file.read_text()
            print("\nNote Content:")
            print(content)
        else:
            print("Note not found!")

    elif choice == "4":
        print("Thank you for using Notes Manager!")
        break

    else:
        print("Invalid choice! Try again.")
