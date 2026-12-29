# Day 01 - Assignment 04 (Module): math_utils.py
# Reusable module containing volume calculation functions for 3D shapes.

import math


def cube_volume(side):
    """Volume of a cube = side^3"""
    return side ** 3


def cuboid_volume(length, width, height):
    """Volume of a cuboid = length * width * height"""
    return length * width * height


def sphere_volume(radius):
    """Volume of a sphere = (4/3) * pi * r^3"""
    return (4 / 3) * math.pi * (radius ** 3)


def cylinder_volume(radius, height):
    """Volume of a cylinder = pi * r^2 * height"""
    return math.pi * (radius ** 2) * height


def cone_volume(radius, height):
    """Volume of a cone = (1/3) * pi * r^2 * height"""
    return (1 / 3) * math.pi * (radius ** 2) * height


if __name__ == "__main__":
    # Quick self-test when executed directly
    print("Self-test math_utils:")
    print("Cube (side=3):", cube_volume(3))
    print("Sphere (r=2):", round(sphere_volume(2), 2))
