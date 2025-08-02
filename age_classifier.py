#!/usr/bin/env python3
"""
Age Classifier

Classifies ages into categories using configurable thresholds.
Default: young (< 21), old (≥ 21)

Author: Zachary Vertner
Date: 2024
"""

def classify_age():
    """
    Prompts user for age and prints classification.
    
    Classifies as "young" if under 21, "old" otherwise.
    """
    age = input("Enter your age: ")
    int_age = int(age)
    
    if int_age < 21:
        print('you are young')
    else:
        print('you are old')

def classify_age_with_threshold(age, threshold=21):
    """
    Classifies age using custom threshold.
    
    Parameters:
        age (int): Age to classify
        threshold (int): Classification boundary (default: 21)
        
    Returns:
        str: "young" or "old"
    """
    if age < threshold:
        return "young"
    else:
        return "old"

def detailed_age_classifier(age):
    """
    Provides detailed age categories.
    
    Parameters:
        age (int): Age to classify
        
    Returns:
        str: Age category (child, teenager, young adult, adult, senior)
    """
    if age < 13:
        return "child"
    elif age < 20:
        return "teenager"
    elif age < 30:
        return "young adult"
    elif age < 65:
        return "adult"
    else:
        return "senior"

if __name__ == "__main__":
    print("Age Classifier")
    print("=" * 15)
    
    classify_age()
    
    test_ages = [15, 20, 21, 25, 30, 45, 70]
    
    print("Simple classification (threshold=21):")
    for age in test_ages:
        result = classify_age_with_threshold(age)
        print(f"Age {age}: {result}")
    
    print("Detailed classification:")
    for age in test_ages:
        result = detailed_age_classifier(age)
        print(f"Age {age}: {result}")
    
