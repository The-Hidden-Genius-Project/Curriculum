# Lesson 6: Computational Thinking in Practice (Capstone)

Bring all four cornerstones together by spotting them in real-world scenarios.

- **Difficulty:** beginner
- **Estimated time:** 30 min
- **Labs lesson id:** `csf-lesson-6-computational-thinking-in-practice`

---

## Putting it all together

You've now met the four cornerstones of computational thinking:

1. **Pattern Recognition** — spot similarities across problems
2. **Algorithmic Thinking** — lay out clear, ordered steps
3. **Abstraction** — focus on what matters, hide what doesn't
4. **Decomposition** — break big problems into small ones

Plus how computers actually represent information through **number systems**.

This lesson ties them together — first by walking through a real problem, then by asking you to *spot* the cornerstones in scenarios from everyday tech.

## A worked example: a shopping cart total

Imagine a small online store. We want to calculate the total cost of items in a cart, applying a 10% discount if the subtotal is over $100. Here's the spec applied through each cornerstone.

### 1. Decomposition

Break the big problem into smaller pieces:
- Add up the prices of all items (the subtotal)
- Check if the subtotal qualifies for the discount
- If it does, apply the discount
- Return the final total

### 2. Pattern recognition

"Add up a list of numbers" is a pattern you've seen many times — counting votes, totaling steps, summing scores. The same shape works for all of them.

### 3. Abstraction

We don't need to model every detail of the store — colors, brands, shipping zones, taxes — for *this* problem. We just need:
- A list of prices
- A way to add them
- A discount rule

### 4. Algorithmic thinking

Here's the plan, in plain English:

1. Start with a subtotal of 0
2. For each price in the cart, add it to the subtotal
3. If the subtotal is greater than 100, multiply it by 0.9 (a 10% discount)
4. Return the result

That plan works word-for-word in JavaScript, Python, C#, or any other language. The *thinking* is the actual skill — the typing is mechanical and language-specific.

## Spotting cornerstones in the wild

Once you know the four cornerstones, you start seeing them everywhere — in apps, games, classroom problems, even your own daily routines. The quiz that follows is a "spot the cornerstone" check: each question gives you a real scenario and asks which cornerstone is in play.

A few rules of thumb to take into the quiz:

- **Breaking one big thing into many smaller things** → Decomposition
- **Noticing a familiar shape across different problems** → Pattern recognition
- **Picking what matters and ignoring the rest** → Abstraction
- **Writing out clear, ordered steps** → Algorithmic thinking

These aren't separate skills you use one at a time — they work together. Most real problems use all four. The quiz focuses on which cornerstone is *most prominent* in each scenario.

## Why this matters

Every program — every app, every website, every game — is built this way. The languages change. The thinking doesn't.

- The **JavaScript** track gives you a syntax to express these ideas in the browser.
- The **Python** track gives you a different syntax for the same ideas.
- The **HTML & CSS** track lets you build the interfaces that wrap around your logic.
- The **Applied AI** track introduces you to programs that learn.

But the foundation is what you just learned. **Computational thinking is the actual skill.** Languages are tools.

## What this lesson gives you

By the end of this capstone, you should be able to:
- Walk through a small problem applying all four cornerstones
- Look at a real-world scenario and identify which cornerstone is being applied
- See how CT applies regardless of programming language

Recommended next steps in Genius Labs:
- **Intro to JavaScript** — see these cornerstones in code, in the browser
- **Python Fundamentals** — same ideas, different syntax
- **HTML & CSS Fundamentals** — build interfaces around your logic. The **Portfolio Capstone (Lessons 9–12)** is where all four cornerstones show up in real project work — decomposing the build, recognizing layout patterns, abstracting with CSS variables, and following a clear build sequence.
- **Applied AI** — when you're ready for programs that learn

## Knowledge check

1. A team is asked to "build a chat app." They split the work into: send a message, receive a message, store messages, log in, show online users. Which cornerstone is most clearly in play?
   - [ ] Number systems
   - [x] Decomposition
   - [ ] Abstraction
   - [ ] Pattern recognition
   > Breaking one big task ("build a chat app") into a list of smaller, workable tasks is decomposition in action.

2. Sarah notices that the code she wrote to find the highest test score looks almost identical to a function she wrote last week to find the most expensive product. She realizes she can reuse the same shape. Which cornerstone is she using?
   - [ ] Decomposition
   - [ ] Algorithmic thinking
   - [x] Pattern recognition
   - [ ] Number systems
   > Recognizing that the same solution shape (looping to find a maximum) applies across different problems is pattern recognition.

3. A team models a "user" in a video game with just three properties: name, level, and inventory. They deliberately leave out favorite color, shoe size, and zodiac sign because none of those matter for the game. Which cornerstone is this?
   - [ ] Pattern recognition
   - [x] Abstraction
   - [ ] Decomposition
   - [ ] Debugging
   > Choosing only the details that matter for the problem and ignoring the rest is the core of abstraction.

4. Before writing any code, Marcus writes: "1. Get the user's input. 2. Check that it's a number. 3. If not, show an error. 4. Otherwise, calculate the result. 5. Display the result." Which cornerstone is this?
   - [ ] Pattern recognition
   - [ ] Abstraction
   - [x] Algorithmic thinking
   - [ ] Decomposition
   > Laying out a clear, ordered, repeatable set of steps to solve a problem is algorithmic thinking.

5. A weather app developer decides to store readings as a number representing tenths of a degree (so 723 means 72.3°F). They're working close to how computers actually represent and store numbers. Which CSF topic does that draw on most?
   - [ ] Pattern recognition
   - [ ] Abstraction
   - [x] Number systems
   - [ ] Decomposition
   > Thinking about how numbers are encoded and stored in a computer is the number systems topic.

6. A student is overwhelmed by "build a portfolio website." Their mentor suggests: first build the homepage, then the about page, then the projects page, then the contact form. Which cornerstone is the mentor demonstrating?
   - [ ] Pattern recognition
   - [ ] Abstraction
   - [ ] Algorithmic thinking
   - [x] Decomposition
   > Splitting a big, scary project into a sequence of small, doable pieces is decomposition.

7. Real problems usually involve multiple cornerstones working together. In the shopping cart example from the docs, which combo did we use?
   - [ ] Only decomposition
   - [ ] Only pattern recognition
   - [x] All four — decomposition, pattern recognition, abstraction, and algorithmic thinking
   - [ ] None — the example didn't need computational thinking
   > The shopping cart broke the problem down (decomposition), reused a familiar summing shape (pattern), kept the model simple (abstraction), and laid out clear steps (algorithm). All four worked together.

8. Why does computational thinking matter regardless of which programming language you use?
   - [ ] It does not — only the language matters
   - [x] Because the thinking is the actual skill; languages are just tools for expressing it
   - [ ] Because all languages have identical syntax
   - [ ] Because computers prefer it
   > The cornerstones apply in every language. Languages are tools — the underlying thinking is what makes you a good programmer.

