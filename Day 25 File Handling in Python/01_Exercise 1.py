with open("my_intro.txt", "w") as file:
    file.write("My name is Onkar")
    file.write("\nI am learning Python")
with open("my_intro.txt", "r") as file:
    content = file.read()
    print(content)