#!/usr/bin/env python3
"""
Regular Hexagon Geometry Calculator

Calculates area and perimeter of regular hexagons.
Formulas: Area = (3√3 × side²) / 2, Perimeter = 6 × side

Author: Zachary Vertner
Date: 2024
"""

import math

class Hexagon:
    """
    Regular hexagon with geometric calculations.
    
    Attributes:
        side (float): Length of one side
    """
    
    def __init__(self, side):
        """
        Initialize hexagon with side length.
        
        Parameters:
            side (float): Side length (must be positive)
        """
        if side <= 0:
            raise ValueError("Side length must be positive")
        self.side = side

    def area(self):
        """
        Calculate area: (3√3 × side²) / 2
        
        Returns:
            float: Area of hexagon
        """
        return (3 * math.sqrt(3) * self.side ** 2) / 2

    def perimeter(self):
        """
        Calculate perimeter: 6 × side
        
        Returns:
            float: Perimeter of hexagon
        """
        return 6 * self.side
    
    def __str__(self):
        return f"Regular Hexagon with side length {self.side}"

if __name__ == "__main__":
    side_length = 1
    my_hexagon = Hexagon(side_length)
    
    print(f"Side length: {side_length}")
    print(f"Perimeter: {my_hexagon.perimeter()}")
    print(f"Area: {my_hexagon.area():.4f}")
