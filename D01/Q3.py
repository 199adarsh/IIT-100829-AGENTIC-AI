import csv

f = open("Products.csv", "r")
reader = csv.DictReader(f, skipinitialspace=True)

count = 0
above = 0
total = 0
quantity = 0
products = []

for row in reader:
    products.append(row)

    count += 1
    price = float(row["Price"])
    total += price
    quantity += int(row["Quantity"])

    if price > 500:
        above += 1

    print(row)

print("Total rows:", count)
print("Products above 500:", above)

if count > 0:
    print("Average price:", total / count)

print("Total stock:", quantity)

category = input("Enter category: ")

for row in products:
    if row["Category"].lower() == category.lower():
        print(row["Product"])

f.close()