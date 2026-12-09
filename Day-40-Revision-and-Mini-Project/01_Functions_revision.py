# Practice 1 Functions
def calculate_average(a, b, c):
    total = a + b + c
    average = total / 3

    print("Total  marks:", total)
    return average


result = calculate_average(80, 75, 85)
print("Average Marks:", result)

print("Practice 2 Default Arguments")
# Practice 2 Default Arguments


def calculate_percentage(obtained_marks, total_marks=300):
    percentage = (obtained_marks / total_marks) * 100
    return percentage


result = calculate_percentage(240)
print(f"Percentage: {result}%")
print("Practice 3 – Lambda Functions")
# Practice 3 – Lambda Functions
check_result = lambda marks: "Pass" if marks >= 40 else "Fail"
print(check_result(75))
print(check_result(30))
print(check_result(40))


print("# Practice 4 – *args Revision")
# Practice 4 – *args Revision


def calculate_student_marks(*args):
    total_marks = sum(args)
    return total_marks


print(calculate_student_marks(80, 75, 90))
print(calculate_student_marks(60, 70, 85, 95))

print("Practice 5 – **kwargs")


# Practice 5 – **kwargs
def student_profile(**kwargs):
    for key, value in kwargs.items():
        print(key, ":", value)


student_profile(name="Onkar", age=23, course="Python", goal="Python developer")

print("Practice 6 – Scope (Local and Global Variables)")

# Practice 6 – Scope (Local and Global Variables)
score = 100


def show_score():
    bonus = 20
    print(f"Score: {score}, Bonus: {bonus}")


show_score()
