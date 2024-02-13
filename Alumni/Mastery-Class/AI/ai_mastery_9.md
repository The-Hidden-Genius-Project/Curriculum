<img src="https://github.com/Hgp-GeniusLabs/Curriculum/blob/10734f2c827128dde773ea4f266d154d46977866/Org-Wide/Assets/hgp_logo_original.png" width="150"/>

# Week 9: Debugging, Try-Catch, and Exceptions

## Overview:
1. Debugging Exercise:

Write a simple Python function with a bug or error, such as an incorrect calculation or logic error.
Intentionally introduce a bug in the code to demonstrate the debugging process.

2. Debugging with VSCode:

Use VSCode's built-in debugger to identify and fix the bug.
Set breakpoints in the code where you suspect the bug might be located.
Step through the code using the debugger to observe variable values and execution flow.

3. Exception Handling Exercise:

Write a Python function that performs a potentially risky operation, such as dividing by zero or accessing a non-existent file.
Introduce a try-except block to handle potential exceptions raised by the risky operation.

4. Exception Handling with try-except:

Use try-except blocks to catch specific exceptions and handle them gracefully.
Demonstrate different ways of handling exceptions, such as displaying an error message, logging the error, or taking alternative actions.

5. Testing and Validation:

Test the corrected code to ensure that the bug has been fixed and that exception handling works as expected.
Validate the behavior of the code under various scenarios, including both normal and exceptional cases.

6. Reflection and Discussion:

Reflect on the debugging and exception handling process.
Discuss the importance of debugging and error handling in software development.
Share insights and lessons learned from the activity.

7. Conclusion:

Summarize key takeaways from the activity.
Encourage participants to continue practicing debugging and exception handling techniques in their own projects.
Provide resources for further learning about debugging tools, best practices, and advanced exception handling techniques.
### Objective:
The objective of this activity is to familiarize Geniuses with debugging techniques in Python using Visual Studio Code (VSCode) and to practice exception handling with try-except blocks.

### Material And Prep:
- Visual Studio Code (VSCode) installed on your system
- Python extension installed in VSCode
- Basic understanding of Python programming concepts

### Key Terms:
- Debugging
- Try
- Catch
- Exception
- Step-through

## Activity (40 minutes)
- Write a simple Python function with a bug or error, such as an incorrect calculation or logic error.
Intentionally introduce a bug in the code to demonstrate the debugging process.

1. Example:

```code
def buggy_function():
    result = 10 / 0  # Intentional division by zero error
    print("Result:", result)

buggy_function()
```

2. Debugging with VSCode:

- Use VSCode's built-in debugger to identify and fix the bug.
- Set breakpoints in the code where you suspect the bug might be located.
- Step through the code using the debugger to observe variable values and execution flow.

3. Example:

- Set a breakpoint at the line result = 10 / 0.
- Run the debugger by clicking on the "Run" menu and selecting "Start Debugging".

4. Exception Handling Exercise:

- Write a Python function that performs a potentially risky operation, such as dividing by zero or accessing a non-existent file.
- Introduce a try-except block to handle potential exceptions raised by the risky operation.
- Example:

```code
def risky_operation():
    try:
        result = 10 / 0  # Potential division by zero error
        print("Result:", result)
    except ZeroDivisionError as e:
        print("Error:", e)

risky_operation()
```

5. Exception Handling with try-except:

- Use try-except blocks to catch specific exceptions and handle them gracefully.
- Demonstrate different ways of handling exceptions, such as displaying an error message, logging the error, or taking alternative actions.
- Example:

``` code
def risky_operation():
    try:
        result = 10 / 0  # Potential division by zero error
        print("Result:", result)
    except ZeroDivisionError as e:
        print("Error:", e)
        # Handle the error gracefully, e.g., by assigning a default value
        result = None
        print("Default result:", result)

risky_operation()
```

6. Testing and Validation:

- Test the corrected code to ensure that the bug has been fixed and that exception handling works as expected.
- Validate the behavior of the code under various scenarios, including both normal and exceptional cases.

7. Reflection and Discussion:

Reflect on the debugging and exception handling process.
Discuss the importance of debugging and error handling in software development.
Share insights and lessons learned from the activity.

8. Conclusion:

Summarize key takeaways from the activity.
Encourage participants to continue practicing debugging and exception handling techniques in their own projects.
Provide resources for further learning about debugging tools, best practices, and advanced exception handling techniques.


## Key Considerations
- Encourage Geniuses to experiment with different debugging features in VSCode, such as watch variables, call stack, and conditional breakpoints.
- Discuss common debugging strategies, such as narrowing down the scope of the problem, using print statements, and leveraging debugger tools effectively.
- Emphasize the importance of thorough testing and robust error handling in writing reliable and maintainable code.
