# Basic Prompting with GitHub Copilot

## Learning Objectives
- Understand how to write effective prompts
- Learn to use comments to guide Copilot
- Practice basic code generation

## What is Prompting?

Prompting is the art of writing comments and code that help GitHub Copilot understand what you want to achieve. Good prompts lead to better suggestions.

## Key Principles

### 1. Be Specific
Instead of:
```python
# Create a function
```

Write:
```python
# Create a function that calculates the area of a circle given the radius
```

### 2. Use Clear Function Names
```python
def calculate_circle_area(radius):
    # GitHub Copilot will likely suggest the correct implementation
```

### 3. Provide Context
```python
import math

def calculate_circle_area(radius):
    """
    Calculate the area of a circle given its radius.
    
    Args:
        radius (float): The radius of the circle
        
    Returns:
        float: The area of the circle
    """
    # Copilot now has more context about what you want
```

## Practice Exercise

Try writing the following prompts and see what Copilot suggests:

1. Create a function that converts Celsius to Fahrenheit
2. Write a function that validates an email address
3. Create a class to represent a bank account with deposit and withdraw methods

## Tips for Better Results

- Start with a clear comment describing the desired functionality
- Use descriptive variable and function names
- Include type hints when possible
- Provide examples in comments when helpful
- Break complex tasks into smaller, more specific prompts

## Next Steps

Once you're comfortable with basic prompting, move on to **02-function-creation.md** to learn more advanced techniques.