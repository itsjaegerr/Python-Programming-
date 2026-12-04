def student_result(name, *marks, **details):

    if len(marks) == 0:
        return 0, 0, 0

    total = sum(marks)
    average = total / len(marks)
    highest = max(marks)

    roll_number = details.get("roll_number", "Not Provided")
    student_class = details.get("student_class", "Not Provided")

    print("\n------ STUDENT DETAILS ------")
    print("Student Name :", name)
    print("Roll Number  :", roll_number)
    print("Class        :", student_class)

    return total, average, highest


student_name = input("Enter student name: ")
roll_number = input("Enter roll number: ")
student_class = input("Enter class: ")

marks = []

n = int(input("Enter number of subjects: "))

for i in range(n):
    mark = float(input(f"Enter marks of subject {i + 1}: "))
    marks.append(mark)


total, average, highest = student_result(
    student_name,
    *marks,
    roll_number=roll_number,
    student_class=student_class
)


print("\n------ STUDENT RESULT ------")

if n > 0:
    print("Total Marks   :", total)
    print("Average Marks :", f"{average:.2f}")
    print("Highest Marks :", highest)
else:
    print("No subject marks were entered.")