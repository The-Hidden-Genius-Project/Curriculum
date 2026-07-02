# Lesson 8: Debugging and Error Handling

**Section:** JavaScript

Learn how to identify and fix errors using debugging tools and error handling

- **Difficulty:** beginner
- **Estimated time:** 60 min
- **Labs lesson id:** `js-lesson-8-debugging`

---

# Lesson 8: Debugging and Error Handling

## 1. Debugging Techniques

Debugging is a critical skill for any developer. It involves identifying why your code does not run as expected and fixing it. Common techniques include setting breakpoints, stepping through the code, checking the console for error messages, and using `console.log()` statements to output values during execution.

### Using console.log() to Debug

```javascript
console.log('Value of x:', x);
```

By logging values at different points in your code, you can trace the flow of execution and identify where things go wrong.

### Browser Developer Tools

Modern browsers come with built-in developer tools that allow you to:
- Inspect HTML elements
- View and edit CSS styles
- Debug JavaScript code with breakpoints
- Monitor network requests
- View console messages and errors

**To open DevTools:**
- Chrome/Edge: Press F12 or Ctrl+Shift+I (Windows) / Cmd+Option+I (Mac)
- Firefox: Press F12 or Ctrl+Shift+I (Windows) / Cmd+Option+I (Mac)
- Safari: Enable Developer menu in Preferences, then press Cmd+Option+I

## 2. Error Handling in JavaScript

Effective error handling ensures that your application can cope with unexpected failures during execution. In JavaScript, this often involves using **try-catch** blocks where you try to execute a block of code and catch any errors that occur.

### Try-Catch Block Example

```javascript
try {
  let result = riskyFunction();
} catch (error) {
  console.error('Error occurred:', error);
}
```

### Types of Errors

- **Syntax Errors**: Mistakes in the code syntax that prevent the code from running (e.g., missing brackets).
- **Runtime Errors**: Errors that occur while the program is running (e.g., trying to access a variable that doesn't exist).
- **Logical Errors**: Errors in the logic of the code that produce incorrect results but don't throw errors.

## Practice

## Exercise 1: Utilize Browser Dev Tools

In this exercise, you'll practice using browser developer tools to debug JavaScript code.

### Instructions:
1. Open your browser's developer tools (F12 or Ctrl+Shift+I / Cmd+Option+I).
2. Navigate to the Console tab.
3. Write code that logs "Debugging test" to the console.
4. Use `console.log()` to output different values and observe them in the console.

**Practice Example:**

### Starter code

```
// Log a test message to the console


// Create a variable and log its value


// Try logging different data types (number, string, boolean, array, object)
```

## Knowledge check

1. What is a common tool used for debugging JavaScript code?
   - [ ] CSS inspector
   - [x] JavaScript console
   - [ ] HTML validator
   - [ ] Network monitor
   > The JavaScript console in browser developer tools is the primary debugging tool.

2. Which statement is true about runtime errors?
   - [ ] They are detected before the code is run
   - [x] They occur while the program is running
   - [ ] They can be fixed by changing browser settings
   - [ ] They do not affect the program's execution
   > Runtime errors occur during program execution, not before or during compilation.

3. How do you handle errors that might occur during the execution of a program in JavaScript?
   - [ ] Ignore the errors
   - [x] Use a try-catch block
   - [ ] Use a for loop
   - [ ] Use an if-else statement
   > Try-catch blocks allow you to catch and handle errors gracefully.

