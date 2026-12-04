file = open("student.txt", "w")

print("------ ENTER STUDENT DETAILS ------")

name = input("Enter student name: ")
roll_no = input("Enter roll number: ")
course = input("Enter course name: ")

file.write("Student Name: " + name + "\n")
file.write("Roll Number: " + roll_no + "\n")
file.write("Course: " + course + "\n")

file.close()

print("\nStudent details written successfully.")



file = open("student.txt", "r")

print("\n------ STUDENT FILE CONTENTS ------")
print(file.read())

file.close()



file = open("student.txt", "a")

print("------ ENTER ADDITIONAL STUDENT DETAILS ------")

name = input("Enter student name: ")
roll_no = input("Enter roll number: ")
course = input("Enter course name: ")

file.write("\nStudent Name: " + name + "\n")
file.write("Roll Number: " + roll_no + "\n")
file.write("Course: " + course + "\n")

file.close()

print("\nAdditional student details appended successfully.")



file = open("student.txt", "r")

print("\n------ READING FILE LINE BY LINE ------")

for line in file:
    print(line, end="")

file.close()



file = open("student.txt", "r")

print("\n\n------ DISPLAYING ALL LINES ------")

lines = file.readlines()

for line in lines:
    print(line, end="")

file.close()

print("\n\nFile closed successfully.")