numbers = input("Enter a list of numbers: ").split(",")

odd = 0
even = 0

for n in numbers:
    n = int(n)

    if n % 2 == 0:
        even = even + 1
    else:
        odd = odd + 1

print("Even numbers:", even)
print("Odd numbers:", odd)