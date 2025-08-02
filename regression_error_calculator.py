#!/usr/bin/env python3
"""
Regression Error Calculator

Calculates regression parameters, predictions, and squared errors for linear regression.
Formulas: slope = r * (σ_y / σ_x), y-intercept = y_mean - (slope * x_mean)

Author: Zachary Vertner
Date: 2024
"""

def calculate_regression_parameters(r, y_std_dev, x_std_dev, y_mean, x_mean):
    """
    Calculate slope and y-intercept for linear regression line.
    
    Parameters:
        r (float): Correlation coefficient
        y_std_dev, x_std_dev (float): Standard deviations
        y_mean, x_mean (float): Means
        
    Returns:
        tuple: (slope, y_intercept)
    """
    slope = r * (y_std_dev / x_std_dev)
    y_intercept = y_mean - (slope * x_mean)
    return slope, y_intercept

def predict_value(slope, y_intercept, x):
    """
    Predict y value using regression line: y = mx + b
    
    Parameters:
        slope, y_intercept (float): Line parameters
        x (float): Input value
        
    Returns:
        float: Predicted y value
    """
    return y_intercept + (slope * x)

def squared_error(actual, predicted):
    """
    Calculate squared error: (actual - predicted)²
    
    Parameters:
        actual, predicted (float): Values to compare
        
    Returns:
        float: Squared error
    """
    error = actual - predicted
    return error ** 2

if __name__ == "__main__":
    # Example data
    r, y_std_dev, x_std_dev = 0.8, 5, 2
    y_mean, x_mean = 10, 5
    x_test, y_actual = 7, 15
    
    # Calculate and display results
    slope, y_intercept = calculate_regression_parameters(r, y_std_dev, x_std_dev, y_mean, x_mean)
    predicted_y = predict_value(slope, y_intercept, x_test)
    error = squared_error(y_actual, predicted_y)
    
    print(f"Regression: y = {slope}x + {y_intercept}")
    print(f"Prediction: {predicted_y}")
    print(f"Squared Error: {error}")
