import json

def save_students():
    with open("students.json", "w" ) as file:
        json.dump(students,file, indent=4)
def load_students():
    try:
        with open("students.json","r") as file:
            return json.load(file)
    except FileNotFoundError:
        return []
    
students = load_students()
print(students)