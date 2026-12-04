import arithmetic

from arithmetic import addition, division

from student import (
    display_student_details,
    calculate_result,
    display_result
)


num1 = 20
num2 = 10

print("------ ARITHMETIC OPERATIONS ------")

print("Addition:", arithmetic.addition(num1, num2))
print("Subtraction:", arithmetic.subtraction(num1, num2))
print("Multiplication:", arithmetic.multiplication(num1, num2))
print("Division:", arithmetic.division(num1, num2))


print("\n------ SELECTED FUNCTIONS ------")

print("Addition:", addition(num1, num2))
print("Division:", division(num1, num2))


name = "Parima"
roll_number = 101
student_class = "MCA Sem I"

marks = [85, 90, 78, 88, 92]


display_student_details(name, roll_number, student_class)


total, average, highest = calculate_result(marks)

display_result(total, average, highest)