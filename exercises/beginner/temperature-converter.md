# Exercise: Temperature Converter

## Difficulty: 🟢 Beginner

## Problem Description

Create a Python program that converts temperatures between Celsius, Fahrenheit, and Kelvin. The program should include functions for each conversion and a simple menu system.

## Requirements

1. Create functions to convert:
   - Celsius to Fahrenheit
   - Fahrenheit to Celsius
   - Celsius to Kelvin
   - Kelvin to Celsius
   - Fahrenheit to Kelvin
   - Kelvin to Fahrenheit

2. Create a main function with a menu system that allows users to:
   - Choose the type of conversion
   - Input the temperature value
   - Display the converted result

3. Include input validation to ensure temperature values are reasonable
4. Add appropriate docstrings to all functions

## Starting Code

```python
#!/usr/bin/env python3
"""
Temperature Converter Program
A simple program to convert temperatures between different scales.
"""

def celsius_to_fahrenheit(celsius):
    """
    Convert Celsius to Fahrenheit.
    
    Args:
        celsius (float): Temperature in Celsius
        
    Returns:
        float: Temperature in Fahrenheit
    """
    # Your implementation here
    pass

# Add more conversion functions here

def main():
    """
    Main function to run the temperature converter program.
    """
    # Your implementation here
    pass

if __name__ == "__main__":
    main()
```

## Expected Output Example

```
Temperature Converter
1. Celsius to Fahrenheit
2. Fahrenheit to Celsius
3. Celsius to Kelvin
4. Kelvin to Celsius
5. Fahrenheit to Kelvin
6. Kelvin to Fahrenheit
7. Exit

Choose an option (1-7): 1
Enter temperature in Celsius: 25
25.0°C = 77.0°F
```

## Hints

- Use clear and descriptive prompts in comments
- Let Copilot suggest the conversion formulas
- For the menu system, describe what you want in comments first
- Use f-strings for clean output formatting
- Consider using a while loop for the menu system

## Bonus Challenges

1. Add error handling for invalid inputs
2. Create a function that automatically detects the input scale
3. Add support for Rankine temperature scale
4. Create a GUI version using tkinter

## Solution Notes

- Focus on writing clear prompts for each function
- Use Copilot to help with input validation
- Let Copilot suggest the menu structure
- Practice using Tab to accept suggestions and Ctrl+Enter to see alternatives