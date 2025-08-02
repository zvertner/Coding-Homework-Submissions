#!/usr/bin/env python3
"""
Circle Geometry Calculator

Calculates area and circumference of circles.
Formulas: Area = π × radius², Circumference = 2 × π × radius

Author: Zachary Vertner
Date: 2024
"""

import math

class Circle:
    """
    Circle with geometric calculations.
    
    Attributes:
        radius (float): Circle radius
    """
    
    def __init__(self, radius):
        """
        Initialize circle with radius.
        
        Parameters:
            radius (float): Circle radius (must be positive)
        """
        if radius <= 0:
            raise ValueError("Radius must be positive")
        self.radius = radius

    def area(self):
        """
        Calculate area: π × radius²
        
        Returns:
            float: Circle area
        """
        return math.pi * (self.radius ** 2)
    
    def circumference(self):
        """
        Calculate circumference: 2 × π × radius
        
        Returns:
            float: Circle circumference
        """
        return 2 * math.pi * self.radius

    def change_size(self, new_radius):
        """
        Update circle radius.
        
        Parameters:
            new_radius (float): New radius (must be positive)
        """
        if new_radius <= 0:
            raise ValueError("Radius must be positive")
        self.radius = new_radius
    
    def __str__(self):
        return f"Circle with radius {self.radius}"

if __name__ == "__main__":
    radius_length = 2
    my_circle = Circle(radius_length)
    
    print(f"Radius: {radius_length}")
    print(f"Area: {my_circle.area():.4f}")
    print(f"Circumference: {my_circle.circumference():.4f}")
    
    my_circle.change_size(3)
    print(f"New radius: {my_circle.radius}")
    print(f"New area: {my_circle.area():.4f}")
