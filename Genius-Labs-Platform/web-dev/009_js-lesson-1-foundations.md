# Lesson 1: Foundations of Programming and JavaScript

**Section:** JavaScript

Learn the fundamentals of JavaScript programming including variables and data types

- **Difficulty:** beginner
- **Estimated time:** 60 min
- **Labs lesson id:** `js-lesson-1-foundations`

---

## What is JavaScript?

JavaScript is a dynamic programming language that is widely used to create interactive websites. JavaScript is what allows for things like the scroll feature on YouTube or Facebook. JavaScript was originally developed for web development to add interactive elements to websites, but it has grown to become one of the most popular programming languages in the world, due to its powerful libraries and frameworks.

## Variables

In programming, variables are a data type that allows the user to store a value within it. In JavaScript, to declare variables you can use the **let** or **const** keyword. Using **let** allows you to change the value of that variable again, later on in the code. For example, if you wanted to track the score of a user in a game. **const** is used when you want the variable to have the same value at all times. This is useful when you keep track of things like a user name.

### Different types of variables

There are many different types of variables but the big 3 are **strings**, **integers**, and **booleans**. Each one of these types has its own unique properties.

**String** variables are used whenever a variable needs to hold a value of a word, phrase, or a message. To create a string, all you do is use either single-quotes or double-quotes around the words that you want to include.

```javascript
const headquarters = 'Oakland, CA';
```

**Integers** are used to assign numbers. Unlike strings, with numbers all you need to write is just the number itself.

```javascript
const idNumber = 01234;
```

**Boolean** variables are used to represent either a **true** or **false** state. This is useful for when you want to track if something is allowed or when you want to update the status of something.

```javascript
let isLightOn = true;
```

## Rules for Identifiers

* Identifiers can include letters, digits, underscores, and dollar signs.
* They must begin with a letter, underscore, or dollar sign.
* Identifiers are case-sensitive.

**Examples of valid identifiers**: firstName, user1, and _id.

**An example of an invalid identifier would be**: 123name

## Knowledge check

1. Which keyword is used to declare a variable that can be reassigned later in the program?
   - [ ] var
   - [x] let
   - [ ] const
   - [ ] assign
   > let allows you to declare a variable that can be reassigned later in the program.

2. Which keyword is used to declare a variable that cannot be reassigned once a value is assigned to it?
   - [ ] var
   - [ ] let
   - [x] const
   - [ ] final
   > const declares a constant variable that cannot be reassigned after its initial assignment.

3. What is the correct way to assign the value "John" to a variable named firstName?
   - [ ] let firstName = "John";
   - [ ] const firstName = 'John';
   - [ ] firstName = "John";
   - [x] Both a and b are correct.
   > Both let firstName = "John"; and const firstName = 'John'; are correct ways to assign the value.

4. In JavaScript, what is a string?
   - [x] A sequence of characters enclosed in single or double quotes
   - [ ] A whole number
   - [ ] A floating-point number
   - [ ] A true or false value
   > A string is a sequence of characters enclosed in single or double quotes.

5. Which of the following is a valid variable identifier in JavaScript?
   - [ ] 123name
   - [ ] first-name
   - [x] firstName
   - [ ] var
   > firstName is valid. Variable names cannot start with numbers or contain hyphens.

6. What is the data type of the value 42?
   - [ ] Float
   - [x] Integer
   - [ ] Boolean
   - [ ] String
   > 42 is a whole number without a decimal point, so it is an integer.

7. What is the data type of the value 3.14?
   - [x] Float
   - [ ] Integer
   - [ ] Boolean
   - [ ] String
   > 3.14 has a decimal point, so it is a float (floating-point number).

8. What is the data type of the value true?
   - [ ] Float
   - [ ] Integer
   - [x] Boolean
   - [ ] String
   > true is a boolean value, which can only be true or false.

9. What is the data type of the value "Hello, world!"?
   - [ ] Float
   - [ ] Integer
   - [ ] Boolean
   - [x] String
   > "Hello, world!" is text enclosed in quotes, making it a string.

10. Which is the correct way to declare and initialize a variable named myName with your name as a string?
   - [ ] let myName = "Your Name";
   - [ ] const myName = 'Your Name';
   - [ ] myName = "Your Name";
   - [x] Both a and b are correct.
   > Both let myName = "Your Name"; and const myName = 'Your Name'; are correct.

