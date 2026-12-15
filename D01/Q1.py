sentence = input("Enter a sentence: ")

characters = len(sentence.replace(" ", ""))

words = len(sentence.split())

vowels = 0

for ch in sentence:
    if ch.lower() in "aeiou":
        vowels += 1

print("Number of characters:", characters)
print("Number of words:", words)
print("Number of vowels:", vowels)