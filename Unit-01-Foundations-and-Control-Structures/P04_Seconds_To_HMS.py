try:
    total_seconds = int(input("Enter time duration in seconds: "))

    if total_seconds < 0:
        print("Invalid Input: Time duration cannot be negative.")
    else:
        hours = total_seconds // 3600
        remaining_seconds = total_seconds % 3600
        minutes = remaining_seconds // 60
        seconds = remaining_seconds % 60

        print("\n--- Time Conversion Result ---")
        print(f"Total Input: {total_seconds} seconds")
        print(f"Formatted  : {hours} Hours, {minutes} Minutes, and {seconds} Seconds")
        print(f"Digital Clock Style: {hours:02d}:{minutes:02d}:{seconds:02d}")

except ValueError:
    print("Error: Please enter a whole integer value for seconds.")
