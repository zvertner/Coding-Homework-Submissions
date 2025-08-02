#!/usr/bin/env python3
"""
Exception Handling Example

Demonstrates try-except blocks for handling division errors and invalid input.

Author: Zachary Vertner
Date: 2024
"""

try:
    a = input('Type a number: ')
    b = input('Type another: ')
    a = int(a)
    b = int(b)
    print(a / b)
except (ZeroDivisionError, ValueError):
    print('Invalid input.')
    
