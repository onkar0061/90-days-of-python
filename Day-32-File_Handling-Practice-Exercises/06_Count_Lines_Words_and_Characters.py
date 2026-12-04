with open("student2.txt","r") as file:
    content = file.readlines()
    words = " ".join(content).split()
    characters = " ".join(content)
    print(f"Total Lines: {len(content)}")
    print(f"Total Words: {len(words)}")
    print(f"Total Characters: {len(characters)}")
    