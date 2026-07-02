# Lesson 3: Loops and Functions

**Section:** JavaScript

Learn how to use loops to repeat actions and functions to organize code

- **Difficulty:** beginner
- **Estimated time:** 60 min
- **Labs lesson id:** `js-lesson-3-loops-functions`

---

# Lesson 3: Loops and Functions

## 1. Looping in JavaScript

Loops are a powerful feature in JavaScript that allow you to repeat actions multiple times. This can be incredibly useful when you want to execute the same code again and again but for different elements or under different conditions.

### For Loop
A **for loop** is used when the number of iterations is known beforehand.

**Syntax:**
```javascript
for (initialExpression; condition; incrementExpression) {
  // Code to execute for each iteration
}
```

**Example:**
```javascript
for (let i = 0; i < 5; i++) {
  console.log(i);
}
// Logs numbers from 0 to 4
```

### While Loop
Used when the number of iterations isn't known beforehand, but you have a condition to meet.

**Syntax:**
```javascript
while (condition) {
  // Code to execute as long as condition is true
}
```

**Example:**
```javascript
let i = 0;
while (i < 5) {
  console.log(i);
  i++;
}
```

### Do...While Loop
Similar to the while loop, but it guarantees that the body of the loop will be executed at least once.

**Syntax:**
```javascript
do {
  // Code to execute
} while (condition);
```

**Example:**
```javascript
let i = 0;
do {
  console.log(i);
  i++;
} while (i < 5);
```

## 2. The Power of Functions

Functions in JavaScript are blocks of code designed to perform a particular task. A function is executed when something invokes (calls) it. Think of someone calling your name to get you to complete a certain action.

### Function Declaration
A function is defined with the **function** keyword, followed by a name, followed by parentheses which can include parameters.

**Example:**
```javascript
function greet(name) {
  console.log(`Hello, ${name}!`);
}
greet('Shawn'); // Outputs: Hello, Shawn!
```

### Why Functions?

- **Reusability**: Once a function is defined, it can be used multiple times without rewriting the same code.
- **Modularity**: Functions allow you to split a complex problem into smaller, more manageable tasks.
- **Scope**: Variables defined inside functions are not accessible from outside, limiting accidental interference.

## Practice

## Exercise 1: Looping Through Arrays

Use a for loop to iterate through an array and print each element to the console.

### Instructions:
1. Create an array named `colors` containing "red", "blue", "green", and "yellow".
2. Write a for loop that goes through each element in the colors array.
3. Inside the loop, use `console.log()` to print each color to the console.

### Starter code

```
// Create an array named colors with four color strings


// Write a for loop to iterate through the colors array


  // Log each color to the console
```

## Knowledge check

1. What is the purpose of a loop in JavaScript?
   - [ ] To stop the execution of functions
   - [x] To repeat a block of code under defined conditions
   - [ ] To declare variables
   - [ ] To create interactive websites
   > Loops are used to repeat a block of code multiple times under specific conditions.

2. Which loop checks its condition before the first iteration?
   - [ ] do...while loop
   - [x] for loop
   - [ ] while loop
   - [ ] All of the above
   > A for loop checks its condition before the first iteration.

3. How do you call a function named calculate in JavaScript?
   - [ ] call calculate();
   - [ ] calculate[];
   - [x] calculate();
   - [ ] function calculate();
   > Functions are called using their name followed by parentheses: calculate();

4. Which statement is true about functions in JavaScript?
   - [ ] Functions cannot return values
   - [ ] Functions must have at least one parameter
   - [x] Functions help to reduce code redundancy
   - [ ] Functions execute automatically when the page loads
   > Functions help reduce code redundancy by allowing code reuse.

5. What will this code do: for (var i = 0; i < 5; i++) { console.log(i); }
   - [ ] It prints numbers from 1 to 5
   - [x] It prints numbers from 0 to 4
   - [ ] It causes an infinite loop
   - [ ] It prints "var i = 0; i < 5; i++"
   > The loop starts at 0 and runs while i < 5, printing 0, 1, 2, 3, 4.

