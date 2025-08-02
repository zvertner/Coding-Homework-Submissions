#!/usr/bin/env python3
"""
Cubed Function

Cubes a user-input number and prints the result.

Author: Zachary Vertner
Date: 2024
"""

def cubed():
    """
    Prompts user for number, cubes it, and prints result.
    """
    x = input('Enter a number you would like to cube: ')
    x = int(x)
    result = x ** 3
    print(result)

if __name__ == "__main__":
    cubed()
