#!/usr/bin/env python3
"""
Optional Parameters Example

Demonstrates function with default parameter values.

Author: Zachary Vertner
Date: 2024
"""

def add_it(x, y=10):
    """
    Adds two numbers with optional second parameter.
    
    Parameters:
        x (int): First number
        y (int): Second number (default: 10)
        
    Returns:
        int: Sum of x and y
    """
    return x + y

if __name__ == "__main__":
    result = add_it(2)
    print(result)
