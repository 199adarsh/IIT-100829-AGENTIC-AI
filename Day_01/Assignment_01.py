# Day 01 - Assignment 01: Sentence Analysis
# Program to count characters, words, and vowels in a user-given sentence.

def analyze_sentence(sentence):
    # Count total characters (including spaces and punctuation)
    char_count = 0
    for ch in sentence:
        char_count += 1

    # Split sentence into words using whitespace and count them
    words = sentence.split()
    word_count = 0
    for _ in words:
        word_count += 1

    # Check each character against vowels (both uppercase and lowercase)
    vowels = "aeiouAEIOU"
    vowel_count = 0
    for ch in sentence:
        if ch in vowels:
            vowel_count += 1

    return char_count, word_count, vowel_count


if __name__ == "__main__":
    user_sentence = input("Enter a sentence: ")
    chars, words, vowels = analyze_sentence(user_sentence)

    print("Number of characters:", chars)
    print("Number of words:", words)
    print("Number of vowels:", vowels)
