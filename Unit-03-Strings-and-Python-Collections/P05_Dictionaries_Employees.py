employees = {
    101: {
        "name": "Amit",
        "department": "IT",
        "salary": 50000
    },

    102: {
        "name": "Priya",
        "department": "HR",
        "salary": 45000
    },

    103: {
        "name": "Rahul",
        "department": "Finance",
        "salary": 60000
    },

    104: {
        "name": "Neha",
        "department": "IT",
        "salary": 55000
    }
}


print("------ EMPLOYEE INFORMATION ------")

for emp_id, details in employees.items():

    print("\nEmployee ID:", emp_id)
    print("Name:", details["name"])
    print("Department:", details["department"])
    print("Salary:", details["salary"])


employees[105] = {
    "name": "Karan",
    "department": "Marketing",
    "salary": 40000
}

print("\nAfter Adding Employee:", employees)


employees[102]["salary"] = 48000

print("\nAfter Updating Employee Salary:", employees[102])


del employees[105]

print("\nAfter Deleting Employee 105:", employees)


print("\n------ DICTIONARY METHODS ------")

print("Employee IDs:", employees.keys())


print("Employee Details:", employees.values())


print("Employee Records:", employees.items())


search_id = int(input("\nEnter Employee ID to search: "))

if search_id in employees:

    print("\nEmployee Found!")

    print("Employee ID:", search_id)
    print("Name:", employees[search_id]["name"])
    print("Department:", employees[search_id]["department"])
    print("Salary:", employees[search_id]["salary"])

else:
    print("Employee Not Found.")


specified_salary = float(input("\nEnter minimum salary: "))

high_salary_employees = {
    emp_id: details
    for emp_id, details in employees.items()
    if details["salary"] > specified_salary
}


print("\n------ EMPLOYEES ABOVE SPECIFIED SALARY ------")

if high_salary_employees:

    for emp_id, details in high_salary_employees.items():

        print("\nEmployee ID:", emp_id)
        print("Name:", details["name"])
        print("Department:", details["department"])
        print("Salary:", details["salary"])

else:
    print("No employees found above the specified salary.")