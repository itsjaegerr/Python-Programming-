import random

print("------ RANDOM LIBRARY OPERATIONS ------")

print("Random Integer:", random.randint(1, 100))

print("Another Random Integer:", random.randint(1, 100))

numbers = [10, 20, 30, 40, 50]

print("\nOriginal List:", numbers)

random_element = random.choice(numbers)

print("Random Element:", random_element)

random.shuffle(numbers)

print("Shuffled List:", numbers)