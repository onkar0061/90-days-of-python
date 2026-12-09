students = {
    "Onkar": [85, 90, 75],
    "Rahul": [35, 45, 50],
    "Amit": [75, 80, 85]
}

print(students)

def calculate_total(marks):
    total = sum(marks)
    return total

def calculate_average(marks):
    total_marks = sum(marks)
    subjects = len(marks)
    average = total_marks / subjects
    return average

marks = students["Onkar"]
print("Total:",calculate_total(marks))
print("Average:",calculate_average(marks))

print("\n3. Pass or Fail Function\n")

# Pass or Fail Function 

def check_result(average):
    if average >= 40 :
        return "Pass"
    else:
        return "Fail"

print(check_result(83.33))
print(check_result(35))
print(check_result(40))

print("\nDisplay student\n")

def display_students():
    for student, marks in students.items():
        
        total = calculate_total(marks)
        average = calculate_average(marks)
        result = check_result(average)
        
        print("Student:", student)
        print(f"Total: {total}")
        print(f"Average: {average:.2f}")
        print(f"Result:{result}")
    
        
display_students()

print("\n")
def find_top_students():
    result = {student: calculate_average(marks)  for student, marks in students.items() if calculate_average(marks) >= 80 }
    return result

print(find_top_students())

def save_results():
    with open("student_results.txt","w") as file:
        for student, marks in students.items():
            total = calculate_total(marks)
            average = calculate_average(marks)
            result = check_result(average)
            file.write(f"Student: {student}\n")
            file.write(f"Average: {average:.2f}\n")
            file.write(f"Total: {total}\n")
            file.write(f"Result: {result}\n\n")
save_results()
print("Student results saved successfully!")

print("\n--- TESTING ---")

print(check_result(35))
print(check_result(40))
print(find_top_students())
        