# Day 01 - Assignment 05: Virtual Environment Package Versions
# Prints the active Python executable and installed versions of requests and numpy.
# Run this script in two different virtual environments to compare library versions.

import sys
import requests
import numpy


def main():
    print("Python Executable:", sys.executable)
    print("requests version :", requests.__version__)
    print("numpy version    :", numpy.__version__)


if __name__ == "__main__":
    main()
