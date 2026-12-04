try:
    percentage = float(input("Enter student's overall percentage: "))

    if percentage < 0 or percentage > 100:
        print("Invalid Input: Percentage must be strictly between 0 and 100.")
    else:
        if percentage >= 90:
            grade = "A+ (Outstanding)"
        elif percentage >= 80:
            grade = "A (Excellent)"
        elif percentage >= 70:
            grade = "B (Very Good)"
        elif percentage >= 60:
            grade = "C (Good)"
        elif percentage >= 50:
            grade = "D (Pass)"
        else:
            grade = "F (Fail)"

        print("\n--- Academic Evaluation Result ---")
        print(f"Percentage Registered: {percentage:.2f}%")
        print(f"Assigned Grade       : {grade}")

except ValueError:
    print("Error: Please enter a valid numerical value for the percentage.")
