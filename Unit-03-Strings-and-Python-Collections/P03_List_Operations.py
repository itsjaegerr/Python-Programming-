n = int(input("Enter number of elements: "))

numbers = []

for i in range(n):
    value = int(input(f"Enter element {i + 1}: "))
    numbers.append(value)

print("\nOriginal List:", numbers)


element = int(input("\nEnter element to insert: "))
position = int(input("Enter position to insert: "))

if 0 <= position <= len(numbers):
    numbers.insert(position, element)
    print("After Insertion:", numbers)
else:
    print("Invalid position.")


remove_element = int(input("\nEnter element to remove: "))

if remove_element in numbers:
    numbers.remove(remove_element)
    print("After Removal:", numbers)
else:
    print("Element not found.")


ascending_list = numbers.copy()
ascending_list.sort()

print("\nAscending Order:", ascending_list)


descending_list = numbers.copy()
descending_list.sort(reverse=True)

print("Descending Order:", descending_list)


if len(numbers) > 0:
    print("\nMaximum Element:", max(numbers))
    print("Minimum Element:", min(numbers))
    print("Sum of Elements:", sum(numbers))
else:
    print("\nList is empty.")


list1 = [10, 20, 30]
list2 = [40, 50, 60]

print("\nList Concatenation:", list1 + list2)


print("List Repetition:", list1 * 2)


if len(numbers) > 0:
    print("First Element:", numbers[0])
    print("Last Element:", numbers[-1])


search_element = int(input("\nEnter element to search: "))

print("Element Present:", search_element in numbers)
print("Element Absent:", search_element not in numbers)


demo_list = [10, 20, 30]

demo_list.append(40)
print("\nAfter append():", demo_list)


demo_list.extend([50, 60])
print("After extend():", demo_list)


demo_list.insert(1, 15)
print("After insert():", demo_list)


demo_list.remove(15)
print("After remove():", demo_list)


demo_list.pop()
print("After pop():", demo_list)


demo_list.sort()
print("After sort():", demo_list)


demo_list.reverse()
print("After reverse():", demo_list)


even_numbers = [x for x in numbers if x % 2 == 0]

odd_numbers = [x for x in numbers if x % 2 != 0]

square_numbers = [x ** 2 for x in numbers]

print("\n------ LIST COMPREHENSION ------")

print("Even Numbers:", even_numbers)
print("Odd Numbers:", odd_numbers)
print("Squares of Numbers:", square_numbers)