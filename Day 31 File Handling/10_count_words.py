with open("student1.txt","r") as file:
    content = file.read()
    print(len(content.split()))