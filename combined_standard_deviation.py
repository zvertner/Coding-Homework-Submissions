#!/usr/bin/env python3
"""
Combined Standard Deviation Calculator

Calculates combined standard deviation from multiple independent values.
Formula: σ_combined = √(σ₁² + σ₂² + ... + σₙ²)

Author: Zachary Vertner
Date: 2024
"""

import math

def calculate_combined_std_deviation(*std_deviations):
    """
    Calculates combined standard deviation from independent values.
    
    Parameters:
        *std_deviations (float): Standard deviation values
        
    Returns:
        float: Combined standard deviation
        
    Raises:
        ValueError: If any standard deviation is negative
    """
    for std_dev in std_deviations:
        if std_dev < 0:
            raise ValueError("Standard deviations must be non-negative")
    
    sum_of_squares = sum(std_dev ** 2 for std_dev in std_deviations)
    return math.sqrt(sum_of_squares)

if __name__ == "__main__":
    std_deviation1 = 24
    std_deviation2 = 7
    
    combined_std_deviation = calculate_combined_std_deviation(std_deviation1, std_deviation2)
    
    print(f"Standard Deviation 1: {std_deviation1}")
    print(f"Standard Deviation 2: {std_deviation2}")
    print(f"Combined SD = √({std_deviation1}² + {std_deviation2}²) = {combined_std_deviation}")
