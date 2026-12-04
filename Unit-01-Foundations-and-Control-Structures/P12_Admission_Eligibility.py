maths = float(input("Enter Mathematics marks: "))
physics = float(input("Enter Physics marks: "))
chemistry = float(input("Enter Chemistry marks: "))

total_marks = maths + physics + chemistry
overall_percentage = (total_marks / 300) * 100

print(f"\nTotal Marks: {total_marks}/300")
print(f"Overall Percentage: {overall_percentage:.2f}%")

if maths >= 50 and physics >= 50 and chemistry >= 50 and overall_percentage >= 60:
    print("**Result: Eligible for Admission**")
else:
    print("**Result: Not Eligible for Admission**")
    print("Reasons for rejection:")
    if maths < 50:
        print("- Mathematics marks are below 50.")
    if physics < 50:
        print("- Physics marks are below 50.")
    if chemistry < 50:
        print("- Chemistry marks are below 50.")
    if overall_percentage < 60:
        print("- Overall percentage is below 60%.")
