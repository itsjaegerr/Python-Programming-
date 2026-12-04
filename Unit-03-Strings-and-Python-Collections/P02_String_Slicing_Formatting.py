full_name = input("Enter student's full name: ").strip()
email = input("Enter email address: ").strip()
mobile = input("Enter mobile number: ").strip()

space_position = full_name.find(" ")

if space_position != -1:
    first_name = full_name[:space_position]
    last_name = full_name[full_name.rfind(" ") + 1:]
else:
    first_name = full_name
    last_name = ""

reversed_name = full_name[::-1]

if "@" in email:
    username, domain = email.split("@", 1)
else:
    username = "Invalid email"
    domain = "Not available"

last_four_digits = mobile[-4:]

print("\n------ STRING INDEXING ------")

if len(full_name) > 0:
    print("First Character:", full_name[0])
    print("Last Character:", full_name[-1])

print("\n------ STUDENT INFORMATION ------")

print(f"Full Name: {full_name}")
print(f"First Name: {first_name}")
print(f"Last Name: {last_name}")
print(f"Reversed Name: {reversed_name}")
print(f"Email Username: {username}")
print(f"Email Domain: {domain}")
print(f"Last Four Mobile Digits: {last_four_digits}")

print("\n------ OTHER FORMATTING METHODS ------")

print("Student Name: {}".format(full_name))
print("Email: %s" % email)