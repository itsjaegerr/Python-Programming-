n = int(input("Enter the total number of students: "))

if n <= 0:
    print("**Please enter a valid number of students greater than 0.**")
else:
    total_marks = 0
    highest = -1.0
    lowest = 101.0
    passed = 0
    failed = 0
    above_75 = 0

    for i in range(1, n + 1):
        marks = float(input(f"Enter marks for student {i} (0-100): "))
        
        while marks < 0 or marks > 100:
            print("Invalid input! Marks must be between 0 and 100.")
            marks = float(input(f"Enter marks for student {i} (0-100): "))
            
        total_marks += marks
        
        if marks > highest:
            highest = marks
            
        if marks < lowest:
            lowest = marks
            
        if marks >= 40:
            passed += 1
        else:
            failed += 1
            
        if marks > 75:
            above_75 += 1

    class_average = total_marks / n

    print("\n--- CLASS PERFORMANCE SUMMARY ---")
    print(f"Class Average: **{class_average:.2f}**")
    print(f"Highest Marks: **{highest:.2f}**")
    print(f"Lowest Marks: **{lowest:.2f}**")
    print(f"Passed Students: **{passed}**")
    print(f"Failed Students: **{failed}**")
    print(f"Students Scoring Above 75%: **{above_75}**")