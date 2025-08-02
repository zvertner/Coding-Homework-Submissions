#!/usr/bin/env python3
"""
Combinations Calculator

Calculates combinations (n choose k) - ways to choose k items from n items.
Formula: C(n,k) = n! / (k! * (n-k)!)

Author: Zachary Vertner
Date: 2024
"""

from math import factorial

def combinations(n, k):
    """
    Calculates number of combinations (n choose k).
    
    Parameters:
        n (int): Total items (non-negative)
        k (int): Items to choose (0 <= k <= n)
        
    Returns:
        int: Number of combinations
        
    Raises:
        ValueError: If k > n or parameters negative
    """
    if k > n:
        raise ValueError("Cannot choose more items than available (k > n)")
    if n < 0 or k < 0:
        raise ValueError("Parameters must be non-negative")
    
    return factorial(n) // (factorial(k) * factorial(n - k))

if __name__ == "__main__":
    test_cases = [
        (3, 2),  # Choose 2 from 3
        (5, 3),  # Choose 3 from 5
        (6, 0),  # Choose 0 from 6
        (4, 4),  # Choose all 4 from 4
    ]
    
    for n, k in test_cases:
        result = combinations(n, k)
        print(f"C({n},{k}) = {result}")
    
    n, k = 3, 2
    result = combinations(n, k)
    print(f"C({n},{k}) = {result}")
                            
