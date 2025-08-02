#!/usr/bin/env python3
"""
Equestrian Object Composition Example

Demonstrates object composition using horse and rider classes.
Shows "has-a" relationships in object-oriented programming.

Author: Zachary Vertner
Date: 2024
"""

class Horse:
    """
    Represents a horse with breed information.
    
    Attributes:
        kind (str): Horse breed or type
    """
    def __init__(self, kind):
        """
        Initialize horse with breed.
        
        Parameters:
            kind (str): Horse breed
        """
        self.kind = kind
    
class Rider:
    """
    Represents a person who rides horses.
    
    Attributes:
        name (str): Rider's name
    """
    def __init__(self, name):
        """
        Initialize rider with name.
        
        Parameters:
            name (str): Rider's name
        """
        self.name = name

class RidingHorse:
    """
    Composite object combining horse and rider.
    
    Attributes:
        horse (Horse): The horse being ridden
        rider (Rider): The person riding
    """
    def __init__(self, horse, rider):
        """
        Initialize riding relationship.
        
        Parameters:
            horse (Horse): Horse object
            rider (Rider): Rider object
        """
        self.horse = horse
        self.rider = rider

    def __str__(self):
        return f"{self.rider.name} is riding an {self.horse.kind}!"

if __name__ == "__main__":
    horse_kind = Horse("Quarter")
    rider_name = Rider("Zach")
    
    riding_horse_instance = RidingHorse(horse_kind, rider_name)
    print(f"Result: {riding_horse_instance}")
