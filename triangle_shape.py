#!/usr/bin/env python3
"""
Triangle Geometry Calculator

Calculates area of triangles using base and height.
Formula: Area = (base × height) / 2

Author: Zachary Vertner
Date: 2024
"""

class Triangle:
    """
    Triangle with geometric calculations.
    
    Attributes:
        base, height (float): Triangle dimensions
    """
    
    def __init__(self, base, height):
        """
        Initialize triangle with base and height.
        
        Parameters:
            base, height (float): Triangle dimensions (must be positive)
        """
        if base <= 0 or height <= 0:
            raise ValueError("Base and height must be positive")
        self.base = base
        self.height = height

    def area(self):
        """
        Calculate area: (base × height) / 2
        
        Returns:
            float: Triangle area
        """
        return (self.base * self.height) / 2
    
    def __str__(self):
        return f"Triangle with base {self.base} and height {self.height}"

if __name__ == "__main__":
    base_length = 4
    height_length = 8
    my_triangle = Triangle(base_length, height_length)
    
    print(f"Base: {base_length}")
    print(f"Height: {height_length}")
    print(f"Area: {my_triangle.area()}")
