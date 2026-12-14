import json

# Python Dictionary
student = {
    "name": "Onkar",
    "age": 23,
    "course": "Python",
    "is_student": True
}
# Convert Python dictionary into JSON string
json_data = json.dumps(student, indent=4)
print("json_data:")
print(json_data)

# Convert JSON string into Python dictionary
python_data = json.loads(json_data)
print("\nPython Dictionary:")
print(python_data)

print("\nStudent Name:", python_data["name"])