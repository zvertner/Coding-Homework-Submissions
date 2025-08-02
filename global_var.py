#!/usr/bin/env python3
"""
Global Variable Example

Demonstrates use of global keyword to modify global variable within function.

Author: Zachary Vertner
Date: 2024
"""

x = 100

def f():
    """
    Increments global variable x and prints result.
    """
    global x
    x += 1
    print(x)

if __name__ == "__main__":
    f()
