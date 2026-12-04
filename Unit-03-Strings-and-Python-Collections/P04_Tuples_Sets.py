student_roll_numbers = (101, 102, 103, 104, 105)

print("------ TUPLE OPERATIONS ------")

print("Student Roll Numbers:", student_roll_numbers)

print("First Roll Number:", student_roll_numbers[0])
print("Last Roll Number:", student_roll_numbers[-1])

print("First Three Roll Numbers:", student_roll_numbers[0:3])

additional_roll_numbers = (106, 107)

combined_tuple = student_roll_numbers + additional_roll_numbers

print("Concatenated Tuple:", combined_tuple)


course1 = {101, 102, 103, 104, 105}
course2 = {104, 105, 106, 107, 108}

print("\n------ SET OPERATIONS ------")

print("Course 1 Students:", course1)
print("Course 2 Students:", course2)

print("Union:", course1.union(course2))

print("Intersection:", course1.intersection(course2))

print("Course 1 Difference:", course1.difference(course2))

print("Symmetric Difference:",
      course1.symmetric_difference(course2))


set_a = {101, 102}
set_b = {101, 102, 103, 104}

print("\n------ SUBSET AND SUPERSET ------")

print("Set A is Subset of Set B:", set_a.issubset(set_b))

print("Set B is Superset of Set A:", set_b.issuperset(set_a))


course1.add(109)

print("\nAfter Adding Element:", course1)


course1.remove(109)

print("After Removing Element:", course1)


even_squares = {x ** 2 for x in range(1, 11) if x % 2 == 0}

print("\n------ SET COMPREHENSION ------")

print("Squares of Even Numbers:", even_squares)