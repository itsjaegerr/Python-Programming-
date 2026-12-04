global_var = 100


def demonstrate_scope():

    local_var = 50

    print("\nInside Function:")
    print("Global Variable:", global_var)
    print("Local Variable:", local_var)


def modify_global():

    global global_var

    global_var = 200

    print("\nModified Global Variable:", global_var)


print("Before Function Calls:")
print("Global Variable:", global_var)


demonstrate_scope()
modify_global()


print("\nAfter Function Execution:")

try:
    print("Local Variable:", local_var)

except NameError:
    print("Local variable cannot be accessed outside the function.")

print("Global Variable:", global_var)


square = lambda x: x * x

cube = lambda x: x * x * x

maximum = lambda a, b: a if a > b else b

addition = lambda a, b: a + b


num = int(input("\nEnter a number: "))

num1 = int(input("Enter first number: "))
num2 = int(input("Enter second number: "))


print("\n------ LAMBDA FUNCTIONS ------")

print("Square:", square(num))
print("Cube:", cube(num))
print("Maximum:", maximum(num1, num2))
print("Addition:", addition(num1, num2))