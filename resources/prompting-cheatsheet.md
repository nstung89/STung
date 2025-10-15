# GitHub Copilot Prompting Cheat Sheet

## Quick Reference for Effective Prompts

### 🎯 Basic Prompting Patterns

**Function Creation**
```python
# Create a function that [does something specific]
def function_name(parameters):
```

**Class Creation**
```python
# Create a class that represents [concept] with [attributes/methods]
class ClassName:
```

**Algorithm Implementation**
```python
# Implement [algorithm name] to [specific purpose]
# Input: [description]
# Output: [description]
```

### 💡 Effective Prompt Techniques

#### 1. Be Specific
❌ `# Sort a list`
✅ `# Sort a list of dictionaries by the 'name' key in ascending order`

#### 2. Include Context
```python
# Given a list of student grades, calculate the average
grades = [85, 92, 78, 96, 88]
```

#### 3. Specify Input/Output
```python
# Function to validate email address
# Input: string (email)
# Output: boolean (True if valid, False otherwise)
```

#### 4. Use Examples
```python
# Convert snake_case to camelCase
# Example: "hello_world" -> "helloWorld"
```

### 🔧 Language-Specific Tips

#### Python
```python
# Use type hints for better suggestions
def process_data(data: List[Dict[str, Any]]) -> Dict[str, int]:

# Include docstrings
def calculate_area(radius: float) -> float:
    """Calculate the area of a circle given its radius."""
```

#### JavaScript/TypeScript
```javascript
// Use JSDoc comments
/**
 * Calculate the sum of an array of numbers
 * @param {number[]} numbers - Array of numbers to sum
 * @returns {number} The sum of all numbers
 */
```

#### Java
```java
// Use clear method signatures with Javadoc
/**
 * Sorts an array of integers using quicksort algorithm
 * @param arr the array to be sorted
 * @param low starting index
 * @param high ending index
 */
public void quickSort(int[] arr, int low, int high) {
```

### 🚀 Advanced Prompting

#### Design Patterns
```python
# Implement the Singleton pattern for a database connection class
# Ensure thread safety and lazy initialization
```

#### Error Handling
```python
# Add comprehensive error handling for file operations
# Handle FileNotFoundError, PermissionError, and IOError
```

#### Testing
```python
# Generate unit tests for the above function
# Include edge cases: empty input, null values, boundary conditions
```

### ⚡ Keyboard Shortcuts

- **Tab** - Accept suggestion
- **Ctrl+Enter** - Show all suggestions
- **Esc** - Dismiss suggestions
- **Alt+]** - Next suggestion
- **Alt+[** - Previous suggestion

### 🎨 Best Practices

1. **Start with comments** - Describe what you want before writing code
2. **Use meaningful names** - Clear variable and function names help Copilot understand context
3. **Break down complex tasks** - Split large problems into smaller, specific prompts
4. **Iterate and refine** - If the first suggestion isn't perfect, refine your prompt
5. **Review suggestions** - Always review and understand generated code
6. **Combine with your knowledge** - Use Copilot as a tool, not a replacement for understanding

### 🐛 Common Pitfalls

❌ **Vague prompts** - "Make this better"
✅ **Specific requests** - "Optimize this function for better performance by reducing time complexity"

❌ **No context** - Writing code without setup
✅ **Rich context** - Include imports, variable declarations, and surrounding code

❌ **Blindly accepting** - Using suggestions without understanding
✅ **Review and adapt** - Understand and modify suggestions as needed