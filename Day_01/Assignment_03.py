# Day 01 - Assignment 03: Products CSV Processing
# Reads Products.csv and performs basic reporting using Python's built-in csv module.

import csv
import os


def load_products(csv_path):
    """Read all rows from the CSV file as a list of dictionaries."""
    products = []
    with open(csv_path, mode="r", newline="", encoding="utf-8") as file:
        reader = csv.DictReader(file)
        for row in reader:
            products.append({
                "ProductID": int(row["ProductID"]),
                "ProductName": row["ProductName"],
                "Category": row["Category"],
                "Price": float(row["Price"]),
                "Quantity": int(row["Quantity"]),
            })
    return products


def main():
    # Resolve Products.csv relative to this script so it works from any directory
    csv_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "Products.csv")

    # a) Read the CSV
    products = load_products(csv_path)

    # b) Print each row in a clean format
    print("=== Product List ===")
    print(f"{'ID':<4} {'Name':<16} {'Category':<14} {'Price':>10} {'Qty':>6}")
    print("-" * 54)
    for item in products:
        print(
            f"{item['ProductID']:<4} "
            f"{item['ProductName']:<16} "
            f"{item['Category']:<14} "
            f"{item['Price']:>10.2f} "
            f"{item['Quantity']:>6}"
        )

    # c) Total number of rows
    total_rows = len(products)
    print("\nTotal number of rows:", total_rows)

    # d) Total number of products priced above 500
    above_500 = 0
    for item in products:
        if item["Price"] > 500:
            above_500 += 1
    print("Total products priced above 500:", above_500)

    # e) Average price of all products
    total_price = 0.0
    for item in products:
        total_price += item["Price"]
    avg_price = total_price / total_rows if total_rows > 0 else 0.0
    print(f"Average price of all products: {avg_price:.2f}")

    # f) List all products belonging to a specific category (user input)
    target_category = input("\nEnter a category to filter (e.g., Electronics): ").strip()
    print(f"Products in category '{target_category}':")
    found = False
    for item in products:
        if item["Category"].lower() == target_category.lower():
            print(f"  - {item['ProductName']} (Price: {item['Price']:.2f}, Qty: {item['Quantity']})")
            found = True
    if not found:
        print("  No products found in this category.")

    # g) Total quantity of all items in stock
    total_quantity = 0
    for item in products:
        total_quantity += item["Quantity"]
    print("\nTotal quantity of all items in stock:", total_quantity)


if __name__ == "__main__":
    main()
