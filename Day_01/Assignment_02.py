# Day 01 - Assignment 02: Count Even and Odd Numbers
# Program to read comma-separated numbers and count even and odd values.

def count_even_odd(numbers):
    even_count = 0
    odd_count = 0

    for num in numbers:
        # A number divisible by 2 with remainder 0 is even; otherwise odd
        if num % 2 == 0:
            even_count += 1
        else:
            odd_count += 1

    return even_count, odd_count


if __name__ == "__main__":
    raw_input = input("Enter comma-separated numbers (e.g., 10, 21, 4, 7, 8): ")

    # Split by comma, strip extra spaces, and convert each non-empty item to int
    number_list = []
    for item in raw_input.split(","):
        cleaned = item.strip()
        if cleaned:
            number_list.append(int(cleaned))

    even_count, odd_count = count_even_odd(number_list)

    print("Even numbers count:", even_count)
    print("Odd numbers count:", odd_count)
