# Practice 1 – Student File Manager
with open("student.txt", "w") as file:
    file.write("Onkar\n")
    file.write("Rahul\n")
    file.write("Amit\n")

with open("student.txt", "r") as file:
    data = file.read()
print(data)

print("Practice 2 – Append Mode (a)")

# Practice 2 – Append Mode (a)

with open("student.txt", "a") as file:
    file.write("Priya\nVijay\n")

with open("student.txt", "r") as file:
    data = file.read()
print(data)

print("Practice 3 – Read Line by Line")

# Practice 3 – Read Line by Line

with open("student.txt", "r") as file:
    for line in file:
        print(line.strip())