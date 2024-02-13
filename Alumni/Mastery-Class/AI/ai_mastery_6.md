<img src="https://github.com/Hgp-GeniusLabs/Curriculum/blob/10734f2c827128dde773ea4f266d154d46977866/Org-Wide/Assets/hgp_logo_original.png" width="150"/>

# Week 6: Python Refresher

## Overview:
1. Introduction to Visual Studio Code (VSCode):
Participants are introduced to VSCode as an integrated development environment (IDE) for writing, debugging, and executing Python code.

2. Setting Up the Project:
Participants create a new Python file named calculator.py within VSCode to serve as the main script for the calculator application.

3. Defining Calculator Functions:
Participants define Python functions for performing basic arithmetic operations, including addition, subtraction, multiplication, and division. These functions serve as the building blocks of the calculator app.

4. Implementing User Interface:
Participants write code to interact with the user through the command line interface (CLI). They display a menu of available operations and prompt the user to enter their choice and input numbers for calculations.

5. Handling User Input and Calculations:
Participants use conditional statements and input handling techniques to validate user input and perform the selected arithmetic operation using the defined calculator functions.

6. Running and Testing the Calculator:
Participants save the calculator.py file and run it within VSCode's integrated terminal. They test the calculator by performing various arithmetic operations to ensure correct functionality and output.

7. Optional Extensions:
Participants are encouraged to extend the functionality of the calculator app by adding features such as exponentiation, square root, or percentage calculations. They may also explore error handling and input validation techniques for enhancing the app's robustness.

8. Conclusion and Reflection:
The lesson concludes with a summary of key learnings and insights gained from building the calculator app. Participants are encouraged to reflect on their experience and explore further enhancements or modifications to the app.

### Objective:
The objective of this activity is to create a command-line calculator application in Python using Visual Studio Code (VSCode). Geniuses will practice Python programming concepts such as functions, user input, and basic arithmetic operations.

### Material And Prep:
1. Visual Studio Code (VSCode) installed on your system
2. Python extension installed in VSCode
3. Basic understanding of Python programming concepts (variables, loops, conditionals, functions)


### Key Terms:
- Python
- Variables
- Loops
- Conditionals
- Functions

## Activity (40 minutes)
1. Open Visual Studio Code:
2. Open Visual Studio Code on your system.

3. Create a New Python File:
Create a new Python file named calculator.py in VSCode.

4. Define Calculator Functions:
Define functions for performing basic arithmetic operations:

``` code
def add(x, y):
    return x + y

def subtract(x, y):
    return x - y

def multiply(x, y):
    return x * y

def divide(x, y):
    if y == 0:
        return "Error: Division by zero"
    else:
        return x / y
```
5. Implement User Interface:
Write code to interact with the user and perform calculations:

```code
def main():
    print("Welcome to Calculator App!")
    while True:
        print("\nOperations:")
        print("1. Addition")
        print("2. Subtraction")
        print("3. Multiplication")
        print("4. Division")
        print("5. Quit")
        choice = input("Enter your choice (1/2/3/4/5): ")

        if choice in ('1', '2', '3', '4'):
            num1 = float(input("Enter first number: "))
            num2 = float(input("Enter second number: "))
            if choice == '1':
                print("Result:", add(num1, num2))
            elif choice == '2':
                print("Result:", subtract(num1, num2))
            elif choice == '3':
                print("Result:", multiply(num1, num2))
            elif choice == '4':
                print("Result:", divide(num1, num2))
        elif choice == '5':
            print("Exiting Calculator App...")
            break
        else:
            print("Invalid input. Please enter a valid choice.")

if __name__ == "__main__":
    main()
```

6. Run the Calculator:
Save the calculator.py file and run it using the Python interpreter within VSCode:

Click on the "Terminal" menu and select "New Terminal".
In the terminal window, navigate to the directory where calculator.py is saved.

7. Run the Python script by typing:
```code
python calculator.py
```

8. Test the Calculator:
Test the calculator by performing various arithmetic operations and ensuring correct outputs.

9. Extension (Optional):
Encourage Geniueses to add additional functionality to the calculator app, such as exponentiation, square root, or percentage calculations.

10. Conclusion:
Summarize the key learnings from the activity and encourage participants to explore further enhancements or modifications to the calculator app.

## Key Considerations
- Understanding of basic Python programming concepts such as functions, conditionals, and user input handling.
- Familiarity with Visual Studio Code (VSCode) as an IDE for Python development.
- Proficiency in building a simple command-line calculator application to perform basic arithmetic operations.
- Application of problem-solving skills to address user requirements and implement desired functionality.
