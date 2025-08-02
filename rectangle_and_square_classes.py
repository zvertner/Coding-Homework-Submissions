#!/usr/bin/env python3
"""
Rectangle and Square Classes

Defines rectangle and square classes with perimeter calculations.
Includes shape identification logic.

Author: Zachary Vertner
Date: 2024
"""

class rectangle:
    """
    Rectangle with height and width.
    
    Attributes:
        height, width (float): Rectangle dimensions
    """
    def __init__(self, h, w):
        """
        Initialize rectangle with height and width.
        
        Parameters:
            h, w (float): Height and width
        """
        self.height = h
        self.width = w

    def perimeter(self):
        """
        Calculate perimeter: 2 × (height + width)
        
        Returns:
            float: Rectangle perimeter
        """
        return (2 * self.height) + (2 * self.width)


class square:
    """
    Square with equal sides.
    
    Attributes:
        side (float): Square side length
    """
    def __init__(self, s):
        """
        Initialize square with side length.
        
        Parameters:
            s (float): Side length
        """
        self.side = s

    def change_size(self, s):
        """
        Update square side length.
        
        Parameters:
            s (float): New side length
            
        Returns:
            float: Updated side length
        """
        self.side = s
        return self.side

    def perimeter(self):
        """
        Calculate perimeter: 4 × side
        
        Returns:
            float: Square perimeter
        """
        return self.side * 4


class what_am_i:
    """
    Shape identifier based on dimensions and sides.
    
    Attributes:
        height, width (float): Shape dimensions
        number_of_sides (int): Number of sides
    """
    def __init__(self, h, w, num_s):
        """
        Initialize shape identifier.
        
        Parameters:
            h, w (float): Height and width
            num_s (int): Number of sides
        """
        self.height = h
        self.width = w
        self.number_of_sides = num_s
        
        if num_s == 3:
            print("I am a triangle")
        elif h == w:
            print("I am a square")
        elif h != w and num_s == 4:
            print("I am a rectangle")
        else:
            print("I don't know if I am a shape")


if __name__ == "__main__":
    my_rectangle = rectangle(4, 6)
    print(my_rectangle.perimeter())

    my_square = square(4)
    print(my_square.perimeter())

    change_my_square = square(5)
    print(change_my_square.perimeter())
