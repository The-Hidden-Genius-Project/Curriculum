# Lesson 5: The DOM and Event Handling

**Section:** JavaScript

Learn how to interact with web page elements and handle user events

- **Difficulty:** beginner
- **Estimated time:** 60 min
- **Labs lesson id:** `js-lesson-5-dom`

---

# Lesson 5: The DOM and Event Handling

## 1. Introduction to the DOM

The **Document Object Model (DOM)** is a structured representation of your HTML document. It acts as a bridge between the content of a web page and the programming languages used to interact with that content, primarily JavaScript. The DOM treats every part of the web page, such as elements and attributes, as nodes in a tree structure. This allows scripts to read and manipulate the page's content, structure, and styles dynamically.

- **DOM Nodes**: Everything in an HTML document is a node (e.g., elements, attributes, text strings).
- **DOM Tree**: A hierarchical look at the nodes that form the structure of your webpage.
- **Elements**: Nodes that represent HTML tags (e.g., `<p>`, `<div>`).

**Example HTML:**
```html
<!DOCTYPE html>
<html>
  <head><title>Sample Page</title></head>
  <body>
    <h1 id="header">Hello, DOM!</h1>
    <button id="clickMe">Click Me!</button>
  </body>
</html>
```

## 2. Handling User Events

User events are actions like mouse clicks, key presses, or screen touches that happen as a user interacts with a web page. JavaScript can respond to these events using **event listeners**.

### Adding an Event Listener
Use the **addEventListener** method to specify the event to listen for and the action to perform.

**Common Event Types:** click, mouseenter, mouseleave, keyup, keydown, etc.

**Example:**
```javascript
document.getElementById('clickMe').addEventListener('click', function() {
  alert('You clicked the button!');
});
```

## Practice

## Exercise 1: Element Selection and Modification

Use JavaScript to select and modify DOM elements.

### Instructions:
1. Select an element with the ID "title" and change its text content to "Welcome to the DOM".
2. Select all paragraphs and change their text color to blue.

**Note:** In a real HTML page, you would have elements like:
```html
<h1 id="title">Original Title</h1>
<p>Paragraph 1</p>
<p>Paragraph 2</p>
```

### Starter code

```
// Select the element with id "title" and change its text content


// Select all paragraph elements and change their color to blue
```

## Knowledge check

1. What does the DOM represent in a web document?
   - [x] The structure of the document as a tree of objects
   - [ ] The style of the document
   - [ ] The content of the document
   - [ ] The server-side code
   > The DOM represents the structure of the document as a hierarchical tree of objects.

2. Which method is used to select an element by its ID in JavaScript?
   - [ ] querySelectorAll
   - [x] getElementById
   - [ ] getElementsByClassName
   - [ ] getElementsByTagName
   > getElementById() is used to select a single element by its ID attribute.

3. How do you add a click event listener to a button in JavaScript?
   - [ ] button.click(function() { ... });
   - [x] button.addEventListener('click', function() { ... });
   - [ ] button.onClick(function() { ... });
   - [ ] button.onclick = function() { ... };
   > addEventListener() is the modern way to attach event handlers to elements.

4. What happens when you call event.preventDefault() inside an event listener?
   - [x] The default action associated with the event is prevented
   - [ ] The event listener is removed
   - [ ] The event is triggered again
   - [ ] Nothing happens; it is not a valid method
   > preventDefault() stops the default behavior of an event from occurring.

