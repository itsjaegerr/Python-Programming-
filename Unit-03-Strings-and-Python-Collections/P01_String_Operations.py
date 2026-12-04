sentence = input("Enter a sentence: ")

print("\nLength of String:", len(sentence))

print("Uppercase:", sentence.upper())
print("Lowercase:", sentence.lower())

cleaned_sentence = sentence.strip()
print("After Removing Spaces:", cleaned_sentence)

old_word = input("\nEnter word to replace: ")
new_word = input("Enter new word: ")

updated_sentence = cleaned_sentence.replace(old_word, new_word)
print("After Replacement:", updated_sentence)

character = input("\nEnter a character to count: ")

if len(character) == 1:
    print("Character Occurrences:", cleaned_sentence.count(character))
else:
    print("Please enter only one character.")

start_text = input("\nEnter substring to check at the beginning: ")
end_text = input("Enter substring to check at the end: ")

print("Starts With:", cleaned_sentence.startswith(start_text))
print("Ends With:", cleaned_sentence.endswith(end_text))

first_string = "Python"
second_string = "Programming"

print("\nConcatenation:", first_string + " " + second_string)

print("Repetition:", first_string * 3)

print("Is 'Python' present?", "Python" in cleaned_sentence)
print("Is 'Java' absent?", "Java" not in cleaned_sentence)