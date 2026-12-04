def get_valid_mark(subject_name):
    while True:
        try:
            mark = float(input(f"Enter marks for {subject_name}: "))
            if 0 <= mark <= 100:
                return mark
            else:
                print("Invalid Input: Marks must be between 0 and 100. Try again.")
        except ValueError:
            print("Error: Please enter a valid number.")

sub1 = get_valid_mark("Subject 1")
sub2 = get_valid_mark("Subject 2")
sub3 = get_valid_mark("Subject 3")
sub4 = get_valid_mark("Subject 4")
sub5 = get_valid_mark("Subject 5")

total_marks = sub1 + sub2 + sub3 + sub4 + sub5
average_marks = total_marks / 5
percentage = (total_marks / 500) * 100

print("\n--- Student Performance Report ---")
print(f"Total Marks Obtained : {total_marks:.2f} / 500")
print(f"Average Marks        : {average_marks:.2f}")
print(f"Percentage           : {percentage:.2f}%")
