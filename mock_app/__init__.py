#!/usr/bin/env python3
"""
Mock application - simulates the cicd-demo application for testing
In production, this would import from the actual deployed application
"""


def greet(name="World"):
    """
    Returns a greeting message
    
    Args:
        name (str): Name to greet
        
    Returns:
        str: Greeting message
    """
    return f"Hello, {name}!"


def add_numbers(a, b):
    """
    Adds two numbers together
    
    Args:
        a (int/float): First number
        b (int/float): Second number
        
    Returns:
        int/float: Sum of the two numbers
    """
    return a + b
