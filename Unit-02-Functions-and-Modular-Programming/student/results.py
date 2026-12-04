def calculate_result(marks):

    if len(marks) == 0:
        return 0, 0, 0

    total = sum(marks)
    average = total / len(marks)
    highest = max(marks)

    return total, average, highest


def display_result(total, average, highest):

    print("\n------ STUDENT RESULT ------")

    print("Total Marks:", total)
    print("Average Marks:", f"{average:.2f}")
    print("Highest Marks:", highest)