# Lesson 2: Arithmetic Operators in JavaScript

**Section:** JavaScript

Learn how to perform mathematical calculations using arithmetic operators

- **Difficulty:** beginner
- **Estimated time:** 60 min
- **Labs lesson id:** `js-lesson-2-operators`

---

# Lesson 2: Arithmetic Operators in JavaScript

## What are Arithmetic Operators?

Arithmetic operators in programming are symbols used to perform mathematical operations on numerical data types. These operations include addition, subtraction, multiplication, division, and finding the remainder of a division.

## The Different Arithmetic Operators

### Addition Operator (+)
Used to add two or more numbers together.

```javascript
let sum = 10 + 5; // sum will be 15
```

### Subtraction Operator (-)
Used to subtract one number from another.

```javascript
let difference = 20 - 8; // difference will be 12
```

### Multiplication Operator (*)
Used to multiply two numbers.

```javascript
let product = 6 * 4; // product will be 24
```

### Division Operator (/)
Used to divide one number by another.

```javascript
let quotient = 50 / 5; // quotient will be 10
```

### Modulus Operator (%)
Returns the remainder of a division operation.

```javascript
let remainder = 15 % 4; // remainder will be 3
```

## Operator Precedence

JavaScript follows operator precedence, meaning certain operators are evaluated before others in an expression. Multiplication and division are evaluated before addition and subtraction. You can use parentheses to override precedence.

```javascript
let result = (10 + 5) * 2; // result will be 30
```

## Practice

## Calculate the Area of a Rectangle

In this exercise, you'll create JavaScript variables to calculate the area of a rectangle. Use arithmetic operators to perform the necessary calculations.

**Hint:** Area is calculated by using length times width.

### Instructions:
1. Define a constant variable named `length` and initialize the value to 5.
2. Define a constant variable named `width` and initialize the value to 10.
3. Define a constant variable named `area` and initialize the value to the calculation of the area using length and width with the multiplication operator.

### Starter code

```
// Define a constant variable named length and set it to 5


// Define a constant variable named width and set it to 10


// Calculate the area using length * width
```

## Knowledge check

1. What are arithmetic operators used for in programming?
   - [ ] To style web pages
   - [x] To perform mathematical operations
   - [ ] To handle user inputs
   - [ ] To create animations
   > Arithmetic operators are used to perform mathematical operations on numerical data.

2. How can you calculate the value of totalCost (itemCost * quantity)?
   - [ ] itemCost % quantity
   - [ ] itemCost / quantity
   - [x] itemCost * quantity
   - [ ] itemCost + quantity
   > The multiplication operator (*) is used to multiply itemCost by quantity.

3. How can you override operator precedence in a JavaScript expression?
   - [ ] By using the comma operator
   - [ ] By using square brackets
   - [x] By using parentheses
   - [ ] By using curly braces
   > Parentheses () can be used to group operations and control the order of evaluation.

4. What is the result of the following JavaScript expression: 15 + 8 * 2?
   - [ ] 38
   - [x] 31
   - [ ] 23
   - [ ] 46
   > Multiplication is evaluated first (8 * 2 = 16), then addition (15 + 16 = 31).

5. What does the modulus operator (%) do in JavaScript?
   - [ ] It multiplies two numbers
   - [ ] It returns the quotient of a division operation
   - [x] It returns the remainder of a division operation
   - [ ] It subtracts two numbers
   > The modulus operator (%) returns the remainder of a division operation.

6. Which arithmetic operator has the highest precedence in JavaScript?
   - [ ] Addition (+)
   - [x] Multiplication (*)
   - [ ] Subtraction (-)
   - [ ] Division (/)
   > Multiplication and division have the same precedence, which is higher than addition and subtraction.

7. What is the purpose of parentheses in arithmetic expressions?
   - [ ] They denote the end of an expression
   - [ ] They specify the beginning of a variable declaration
   - [x] They group operations to control the order of evaluation
   - [ ] They indicate the start of a function definition
   > Parentheses group operations together and control the order in which they are evaluated.

8. If an item costs $25 and a user purchases 3 of them, what operation calculates the total cost?
   - [ ] Subtraction (-)
   - [x] Multiplication (*)
   - [ ] Division (/)
   - [ ] Modulus (%)
   > Multiplication (*) is used to calculate the total cost: 25 * 3 = 75.

9. If an assignment is worth 100 points and a student scores 85, which operation calculates the percentage?
   - [ ] Addition (+)
   - [ ] Subtraction (-)
   - [ ] Multiplication (*)
   - [x] Division (/)
   > Division (/) is used to calculate percentage: 85 / 100 = 0.85 or 85%.

10. If a user's monthly income is $3000 and they spend $1200 on expenses, which operation calculates remaining balance?
   - [ ] Addition (+)
   - [x] Subtraction (-)
   - [ ] Multiplication (*)
   - [ ] Division (/)
   > Subtraction (-) is used to find the remaining balance: 3000 - 1200 = 1800.

