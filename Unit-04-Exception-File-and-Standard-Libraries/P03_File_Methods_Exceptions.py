print("------ FILE HANDLING AND EXCEPTION HANDLING ------")

try:
    file = open("student.txt", "r")

    print("\nFile Name:", file.name)
    print("File Mode:", file.mode)

    print("\n------ USING read() ------")
    content = file.read()
    print(content)

    print("Current File Position:", file.tell())

    file.seek(0)
    print("\nFile Position After seek(0):", file.tell())

    print("\n------ USING readline() ------")
    file.seek(0)

    first_line = file.readline()
    print(first_line, end="")

    second_line = file.readline()
    print(second_line, end="")

    print("\n\n------ USING readlines() ------")
    file.seek(0)

    lines = file.readlines()

    for line in lines:
        print(line, end="")

except FileNotFoundError:
    print("Error: The specified file does not exist.")

except PermissionError:
    print("Error: Permission denied while accessing the file.")

else:
    print("\n\nFile operations completed successfully.")

finally:
    if "file" in locals() and not file.closed:
        file.close()
        print("File closed successfully.")
    else:
        print("File could not be opened or is already closed.")