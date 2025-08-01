# This file defines basic calculator functions: add, subtract, multiply, and divide

def add(x, y):
    # Returns the sum of x and y XXXXXXX
    return x + y

def subtract(x, y):
    # Returns the difference of x and y
    return x - y

def multiply(x, y):
    # Returns the product of x and y
    return x * y

def divide(x, y):
    # Returns the quotient of x and y if y is not zero
    # Returns an error message if y is zero to avoid division by zero
    if y != 0:
        return x / y
    else:
        return "Division by zero error"