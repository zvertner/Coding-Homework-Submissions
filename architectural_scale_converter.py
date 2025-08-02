#!/usr/bin/env python3
"""
Architectural Scale Converter

Converts feet to millimeters on 1:100 scale for architectural drawings.
Formula: (feet * 304.8) / 100

Author: Zachary Vertner
Date: 2024
"""

def mmscale1to100(feet):
    """
    Convert feet to millimeters at 1:100 scale.
    
    Parameters:
        feet (float or int): Measurement in feet
        
    Returns:
        float: Measurement in millimeters at 1:100 scale
    """
    result = (feet * 304.8) / 100
    return result

if __name__ == "__main__":
    test_measurement = 86
    result = mmscale1to100(test_measurement)
    print(f"Converting {test_measurement} feet to 1:100 scale:")
    print(f"Result: {result} mm")
    
