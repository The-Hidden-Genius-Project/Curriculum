# Lesson 4: Understanding Functions in JavaScript

**Section:** JavaScript

Deep dive into functions, parameters, return values, and scope

- **Difficulty:** beginner
- **Estimated time:** 60 min
- **Labs lesson id:** `js-lesson-4-functions`

---

# Lesson 4: Understanding Functions in JavaScript

## What are Functions?

In JavaScript, a function is a block of code designed to perform a specific task. Functions can take inputs (parameters) and return outputs (values). They are powerful tools for structuring programs and making them more modular.

## Defining and Calling Functions

To define a function in JavaScript, you use the **function** keyword followed by the function name and parentheses () containing any parameters the function may take. You can call a function by using its name followed by parentheses and passing any required arguments.

**Example:**
```javascript
function greet(name) {
  return 'Hello, ' + name + '!';
}
console.log(greet('Sarah')); // Output: Hello, Sarah!
```

## Parameters and Arguments

Functions can accept **parameters**, which act as placeholders for values that will be passed into the function when it's called. **Arguments** are the actual values passed into the function when it's invoked.

## Return Values

Functions can return values using the **return** statement. This allows functions to perform calculations, manipulate data, or produce desired outputs.

```javascript
function square(number) {
  return number * number;
}
let result = square(5);
console.log(result); // Output: 25
```

## Arrow Functions

In modern JavaScript, you can also use **arrow functions**, which provide a more concise syntax for writing functions.

```javascript
const double = (number) => {
  return number * 2;
};
console.log(double(10)); // Output: 20
```

## Practice

## Create an Add Function

In this exercise, you'll create a JavaScript function called `add` to add two numbers together using the addition operator.

### Instructions:
1. Define a function called `add` that takes in the parameters of two numbers.
2. Define a variable called `sum` that is the result of the two numbers added together.
3. Return the variable `sum`.
4. Test your function by calling it with two numbers and logging the result.

### Starter code

```
// Define a function called add that takes two parameters


  // Create a variable called sum that adds the two parameters


  // Return the sum


// Test your function by calling it with two numbers (e.g., 5 and 3)
```

## Knowledge check

1. Which keyword is used to define a function in JavaScript?
   - [ ] let
   - [x] function
   - [ ] var
   - [ ] const
   > The function keyword is specifically used for creating functions.

2. How do you call a function named "calculateArea" in JavaScript?
   - [x] calculateArea();
   - [ ] call calculateArea();
   - [ ] function calculateArea();
   - [ ] calculateArea[];
   > Functions are called using their name followed by parentheses.

3. What is the purpose of defining functions in JavaScript?
   - [ ] To declare variables
   - [x] To encapsulate reusable code blocks
   - [ ] To create loops
   - [ ] To perform mathematical operations
   > Functions encapsulate code blocks that can be reused throughout your program.

4. What are placeholders for values that are passed into a function when it's called?
   - [x] Parameters
   - [ ] Variables
   - [ ] Arguments
   - [ ] Expressions
   > Parameters are placeholders defined when you declare the function.

5. How do you specify parameters when defining a function?
   - [x] Inside parentheses after the function name
   - [ ] Before the function keyword
   - [ ] Separated by commas within curly braces
   - [ ] After the return keyword
   > Parameters are specified inside parentheses after the function name.

6. What happens if you call a function without providing the required number of arguments?
   - [ ] An error is thrown
   - [ ] The function executes with default values
   - [ ] The missing arguments are automatically added
   - [x] It depends on the function's implementation
   > The behavior depends on how the function is written; missing arguments become undefined.

7. Where are variables declared inside a function typically accessible?
   - [x] Only within the function
   - [ ] Only outside the function
   - [ ] Both within and outside the function
   - [ ] Neither within nor outside the function
   > Variables declared inside a function are scoped to that function only.

8. What happens if you declare a variable inside a function with the same name as a global variable?
   - [ ] The global variable is overwritten
   - [ ] An error is thrown
   - [x] Both variables coexist with their respective scopes
   - [ ] It depends on the variable type
   > The local variable shadows the global variable within the function scope.

9. How can you access a variable declared inside a function from outside the function?
   - [ ] By using the let keyword
   - [ ] By using the var keyword
   - [ ] By using the function name
   - [x] You cannot access it from outside the function
   > Variables declared inside a function are not accessible from outside due to function scope.

10. What keyword is used to return a value from a function in JavaScript?
   - [ ] break
   - [ ] yield
   - [x] return
   - [ ] continue
   > The return keyword is used to return a value from a function.

