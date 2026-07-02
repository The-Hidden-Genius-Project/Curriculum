# Lesson 9: JavaScript Frameworks and Libraries

**Section:** JavaScript

Introduction to popular JavaScript frameworks and libraries

- **Difficulty:** beginner
- **Estimated time:** 60 min
- **Labs lesson id:** `js-lesson-9-frameworks`

---

# Lesson 9: JavaScript Frameworks and Libraries

## What are Frameworks and Libraries?

As you continue your journey in JavaScript, you'll encounter **frameworks** and **libraries** — tools that make development faster and easier by providing pre-written code for common tasks.

### Library vs Framework

- **Library**: A collection of pre-written code that you can call when you need it. You are in control of when and how to use it. Example: jQuery, Lodash.
- **Framework**: A complete structure for building applications. The framework is in control, and you fill in the details. Example: React, Angular, Vue.

## Popular JavaScript Libraries

### jQuery
A fast, small, and feature-rich JavaScript library that simplifies HTML document traversal, event handling, and animation.

```javascript
// jQuery example
$('#myButton').click(function() {
  alert('Button clicked!');
});
```

### Lodash
A utility library that provides helpful functions for working with arrays, objects, and other data types.

```javascript
// Lodash example
const array = [1, 2, 3, 4, 5];
const doubled = _.map(array, n => n * 2);
```

## Popular JavaScript Frameworks

### React
A JavaScript library for building user interfaces, maintained by Facebook. React allows you to build reusable UI components.

```javascript
// React component example
function Welcome(props) {
  return <h1>Hello, {props.name}</h1>;
}
```

### Angular
A platform and framework for building single-page client applications using HTML and TypeScript, maintained by Google.

### Vue.js
A progressive framework for building user interfaces. Vue is designed to be incrementally adoptable.

## Why Use Frameworks and Libraries?

1. **Speed up development**: Pre-built components and functions save time.
2. **Code organization**: Frameworks provide structure and best practices.
3. **Community support**: Popular frameworks have large communities and extensive documentation.
4. **Solve common problems**: Many frameworks handle routing, state management, and other common needs.
5. **Cross-browser compatibility**: Libraries like jQuery handle browser differences for you.

## Getting Started

While it's exciting to learn about these tools, it's important to first master the fundamentals of JavaScript (which you've been doing!). Once you're comfortable with vanilla JavaScript, you'll find it much easier to pick up any framework or library.

### Next Steps in Your Learning Journey

1. **Practice vanilla JavaScript**: Build projects without frameworks to solidify your understanding.
2. **Choose a framework**: Based on your goals, pick one framework to learn (React is a popular starting point).
3. **Build projects**: The best way to learn is by building real applications.
4. **Join communities**: Participate in forums, attend meetups, and collaborate with others.

## Resources for Continued Learning

- **MDN Web Docs**: Comprehensive JavaScript documentation
- **FreeCodeCamp**: Free coding courses and projects
- **JavaScript.info**: Modern JavaScript tutorial
- **Official framework documentation**: React, Vue, Angular sites have excellent tutorials

Remember: Every expert was once a beginner. Keep coding, keep learning, and don't be afraid to make mistakes — they're part of the learning process!

## Practice

This lesson is reading and quiz only. Take your time to understand the concepts about frameworks and libraries, then complete the quiz to test your knowledge.

### Starter code

```
// No coding activity for this lesson
// Focus on understanding the concepts and taking the quiz
```

## Knowledge check

1. What is the main difference between a library and a framework?
   - [ ] Libraries are larger than frameworks
   - [x] In a library you call the code; in a framework the framework calls your code
   - [ ] Frameworks are always faster
   - [ ] There is no difference
   > With libraries, you are in control and call the library code. With frameworks, the framework is in control.

2. Which of the following is a JavaScript framework?
   - [ ] jQuery
   - [ ] Lodash
   - [x] React
   - [ ] Axios
   > React is a framework/library for building user interfaces, while jQuery and Lodash are utility libraries.

3. What is jQuery primarily used for?
   - [ ] Building mobile apps
   - [x] Simplifying HTML manipulation and event handling
   - [ ] Creating databases
   - [ ] Writing server-side code
   > jQuery simplifies HTML document traversal, manipulation, event handling, and animation.

4. Which company maintains React?
   - [ ] Google
   - [x] Facebook
   - [ ] Microsoft
   - [ ] Apple
   > React is maintained by Facebook (Meta).

5. Why is it important to learn vanilla JavaScript before frameworks?
   - [ ] Frameworks are harder than vanilla JavaScript
   - [x] Understanding fundamentals makes learning frameworks easier
   - [ ] Frameworks are becoming obsolete
   - [ ] Vanilla JavaScript is more popular
   > A strong foundation in vanilla JavaScript makes it much easier to understand and use any framework.

6. What is one benefit of using frameworks and libraries?
   - [ ] They make your code slower
   - [ ] They require more code to be written
   - [x] They speed up development with pre-built components
   - [ ] They only work in certain browsers
   > Frameworks and libraries provide pre-built components and functions that speed up development.

7. Which framework is known for being "incrementally adoptable"?
   - [ ] Angular
   - [ ] React
   - [x] Vue.js
   - [ ] jQuery
   > Vue.js is designed to be incrementally adoptable, meaning you can use as much or as little as you need.

8. What is the best way to learn a new framework?
   - [ ] Only read documentation
   - [ ] Only watch videos
   - [x] Build real projects with it
   - [ ] Memorize all its methods
   > The best way to learn is by building real applications and practicing hands-on.

