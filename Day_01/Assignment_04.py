# Day 01 - Assignment 04: Using math_utils Module
# Demonstrates importing and calling 3D shape volume functions from math_utils.

import math_utils


def main():
    print("=== 3D Shapes Volume Calculator ===")
    print("1. Cube")
    print("2. Cuboid")
    print("3. Sphere")
    print("4. Cylinder")
    print("5. Cone")

    choice = input("Choose a shape (1-5): ").strip()

    if choice == "1":
        side = float(input("Enter side length: "))
        print(f"Volume of Cube: {math_utils.cube_volume(side):.2f}")
    elif choice == "2":
        length = float(input("Enter length: "))
        width = float(input("Enter width: "))
        height = float(input("Enter height: "))
        print(f"Volume of Cuboid: {math_utils.cuboid_volume(length, width, height):.2f}")
    elif choice == "3":
        radius = float(input("Enter radius: "))
        print(f"Volume of Sphere: {math_utils.sphere_volume(radius):.2f}")
    elif choice == "4":
        radius = float(input("Enter radius: "))
        height = float(input("Enter height: "))
        print(f"Volume of Cylinder: {math_utils.cylinder_volume(radius, height):.2f}")
    elif choice == "5":
        radius = float(input("Enter radius: "))
        height = float(input("Enter height: "))
        print(f"Volume of Cone: {math_utils.cone_volume(radius, height):.2f}")
    else:
        print("Invalid choice.")


if __name__ == "__main__":
    main()
