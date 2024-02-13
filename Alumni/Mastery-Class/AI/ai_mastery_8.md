<img src="https://github.com/Hgp-GeniusLabs/Curriculum/blob/10734f2c827128dde773ea4f266d154d46977866/Org-Wide/Assets/hgp_logo_original.png" width="150"/>

# Week 3: Phython Libraries

## Overview:
- Visual Studio Code (VSCode) installed on your system
- Python extension installed in VSCode
- Basic understanding of Python programming concepts (functions, file I/O)
- Optional: Knowledge of basic SQL (Structured Query Language) for database operations

### Objective:
- Practice Supervised Learning

### Material And Prep:
[Teachable Machine 2](https://teachablemachine.withgoogle.com)

[Jumping Game](https://teachable-arcade.glitch.me/)


### Key Terms:
- Supervised Learning
- Models
- Probabilities
- 1:1 relationship
- Classical Algorithms

## Activity (40 minutes)
1. Importing Modules:

``` code
import csv
import os
```
- We import the csv module to work with CSV files for storing and reading recipe data.
- We import the os module to perform file-related operations such as checking if a file exists.

2. Defining Constants:

 ```code
DATABASE_FILE = 'recipes.csv'
```

- We define a constant DATABASE_FILE to store the filename of our recipe database (a CSV file).

3. Defining Functions:

add_recipe(name, ingredients, instructions): Adds a new recipe to the database.
view_all_recipes(): Views all recipes stored in the database.
search_recipe(name): Searches for a recipe by name in the database.
delete_recipe(name): Deletes a recipe by name from the database.

- Main Function:

``` code
def main():
    # Display welcome message
    print("Welcome to Recipe App!")
    
    # Main loop for user interaction
    while True:
        print("\nOperations:")
        print("1. Add Recipe")
        print("2. View All Recipes")
        print("3. Search Recipe")
        print("4. Delete Recipe")
        print("5. Quit")
        choice = input("Enter your choice (1/2/3/4/5): ")

        if choice == '1':
            # Add a new recipe
            name = input("Enter recipe name: ")
            ingredients = input("Enter ingredients: ")
            instructions = input("Enter instructions: ")
            add_recipe(name, ingredients, instructions)
        elif choice == '2':
            # View all recipes
            print("All Recipes:")
            view_all_recipes()
        elif choice == '3':
            # Search for a recipe
            name = input("Enter recipe name to search: ")
            search_recipe(name)
        elif choice == '4':
            # Delete a recipe
            name = input("Enter recipe name to delete: ")
            delete_recipe(name)
            print("Recipe deleted successfully.")
        elif choice == '5':
            # Quit the application
            print("Exiting Recipe App...")
            break
        else:
            print("Invalid input. Please enter a valid choice.")
```

4. Checking Database File Existence:

```code
if __name__ == "__main__":
    # Check if the database file exists, if not, create it
    if not os.path.isfile(DATABASE_FILE):
        with open(DATABASE_FILE, 'w', newline='') as file:
            writer = csv.writer(file)
            writer.writerow(['Name', 'Ingredients', 'Instructions'])

    # Call the main function to start the application
    main()
```

- We check if the database file exists (recipes.csv). If not, we create it and write a header row.
Then, we call the main() function to start the application.

5. Explanation of Database Operations:
Each database operation function (add_recipe, view_all_recipes, search_recipe, delete_recipe) performs specific tasks related to managing recipe data in the CSV file.
For example, add_recipe adds a new recipe to the CSV file, while view_all_recipes reads and displays all recipes from the file.

## Key Considerations
- Understanding of basic database design principles and file handling in Python.
- Proficiency in implementing a command-line interface for user interaction.
- Familiarity with function definition and usage for performing database operations.
- Application of error handling and input validation techniques to ensure application robustness.
- Experience in testing and iterating on a Python application to achieve desired functionality.

