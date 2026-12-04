from datetime import datetime, date

print("------ DATETIME LIBRARY OPERATIONS ------")

current_datetime = datetime.now()

print("Current Date and Time:", current_datetime)

print("\nDay:", current_datetime.day)
print("Month:", current_datetime.month)
print("Year:", current_datetime.year)

print("\n------ DATE DIFFERENCE ------")

date1 = date(2026, 1, 1)
date2 = date(2026, 12, 31)

difference = date2 - date1

print("First Date:", date1)
print("Second Date:", date2)
print("Difference Between Dates:", difference.days, "days")