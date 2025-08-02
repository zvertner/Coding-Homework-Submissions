#!/usr/bin/env python3
"""
Number Parity Checker

Determines if numbers are even or odd using modulo operator.
Even: divisible by 2 (remainder 0), Odd: not divisible by 2

Author: Zachary Vertner
Date: 2024
"""

def even_odd():
    """
    Prompts user for number and prints even/odd classification.
    """
    n = input('Type a number: ')
    n = int(n)
    
    if n % 2 == 0:
        print('n is even')
    else:
        print('n is odd')

def check_parity(number):
    """
    Checks if number is even or odd.
    
    Parameters:
        number (int): Number to check
        
    Returns:
        str: "even" or "odd"
    """
    if number % 2 == 0:
        return "even"
    else:
        return "odd"

if __name__ == "__main__":
    print("Number Parity Checker")
    print("=" * 25)
    
    for i in range(3):
        print(f"Round {i + 1}:")
        even_odd()
    
    test_numbers = [2, 3, 10, 15, 0, -1, -4]
    
    for num in test_numbers:
        result = check_parity(num)
        print(f"{num} is {result}")
