<img src="https://github.com/Hgp-GeniusLabs/Curriculum/blob/10734f2c827128dde773ea4f266d154d46977866/Org-Wide/Assets/hgp_logo_original.png" width="150"/>

**Applied Artificial Intelligence (AAI) -- Summer Intensive**
============================================================

**Week 1 - Day 2**
------------------

**UI/UX & Human-Centered AI Design (Make It Feel Real)**
--------------------------------------------------------

* * * * *

**Duration**
------------

4 Hours (240 minutes)

* * * * *

**Lesson Overview**
-------------------

Day 2 focuses on **design as decision-making**. Geniuses learn that AI products succeed or fail based on **clarity, usability, and trust**, not intelligence alone. Geniuses redesign yesterday's app so a **new user can understand it instantly**---without explanation.

By the end of the day, geniuses will transform a "barely working" app into a **clear SaaS-style product interface**.

* * * * *

**Objectives**
--------------

By the end of Day 2, geniuses will be able to:

-   Explain the difference between **UI** and **UX**

-   Identify poor design and explain why it fails users

-   Design an interface around **user needs**

-   Improve their frontend with structure, labels, and interaction

-   Add **quick-action buttons** that guide user behavior

* * * * *

**Materials**
-------------

-   Laptops with VS Code

-   Yesterday's working project (`aai-week1`)

-   Paper (printer paper or notebook paper)

-   Markers or pens

-   Projector

-   Whiteboard

* * * * *

**Standards**
-------------

-   Human-Centered Design

-   Product Thinking

-   Computational Creativity

-   Responsible Computing (trust & clarity)

* * * * *

**Lesson Activity**
===================

* * * * *

**Block 1: Icebreaker -- "The Confusing App Challenge"**
-------------------------------------------------------

### **Time**

20 minutes

### **Purpose**

Help geniuses *feel* the pain of bad design before fixing it.

### **Room Setup**

-   Geniuses seated in a circle or facing forward

### **How to Run It**

1.  Ask for one volunteer

2.  Say:

    > "Describe an app that frustrates you ---\
    > but do NOT say its name."

3.  Volunteer describes the experience

4.  Class guesses the app

5.  Ask the group:

    -   What part was confusing?

    -   What did the app assume the user knew?

    -   How did it make you feel?

### **Key Teaching Line (Say This Exactly)**

> "If users are confused, the product failed ---\
> even if the code is perfect."

### **Success Looks Like**

-   Geniuses describe **feelings** (lost, annoyed, rushed)

-   Geniuses realize design affects trust

* * * * *

**Block 2: Slides -- UI vs UX for AI Products**
----------------------------------------------

### **Time**

30 minutes

### **Purpose**

Give shared language for design decisions.

### **Tool**

Gamma AI (or Google Slides)

### **Gamma Slide Prompts (Paste These)**

1.  "What is UI?"

2.  "What is UX?"

3.  "Why smart AI still fails"

4.  "Designing for humans, not engineers"

5.  "Friction kills products"

6.  "Trust is part of UX"

### **How to Teach**

-   After each slide, ask:

    -   "Where have you experienced this?"

    -   "What happens when trust is broken?"

### **Instructor Script (Key Line)**

> "AI doesn't earn trust.\
> Design earns trust."

* * * * *

**Block 3: Non-Tech Activity -- Paper Prototyping (Human-First Design)**
-----------------------------------------------------------------------

### **Time**

40 minutes

### **Purpose**

Design before coding.

### **Materials**

-   Paper

-   Markers / pens

### **Instructions to Geniuses**

> "You are designing for someone who has\
> **never seen your product before**."

### **Steps**

1.  Geniuses work in pairs

2.  On paper, draw:

    -   Home screen

    -   Input area

    -   Output/result area

3.  Label:

    -   Who this is for

    -   What problem it solves

4.  Swap papers with another pair

5.  The receiving pair must try to use it **without explanation**

### **Debrief Questions**

-   What confused you?

-   What was clear?

-   What assumptions did the designer make?

### **Success Looks Like**

-   Geniuses redesign based on feedback

-   Less talking, more drawing and iterating

* * * * *

**Block 4: Coding Block -- UI/UX Upgrade Sprint**
------------------------------------------------

### **Time**

2 Hours

### **Purpose**

Turn yesterday's "working app" into a **clear SaaS interface**.

* * * * *

**Part A: Add Product Clarity (Purpose + User)**
------------------------------------------------

### **Instructor Setup**

Ask geniuses to open:

-   `frontend/index.html`

-   `frontend/app.js`

### **What to Say**

> "Your app should explain itself\
> in 5 seconds or less."

* * * * *

### **Starter Code -- Add to `index.html`**
```
<section>
  <h2>What does this product do?</h2>
  <p><strong>For:</strong> <span id="user">TODO: describe the user</span></p>
  <p><strong>Problem:</strong> <span id="problem">TODO: describe the problem</span></p>
</section>
```

### **Student Tasks**

-   Fill in user description

-   Fill in problem description

-   Make language simple (no tech words)

* * * * *

**Part B: Guided Interaction -- Quick Action Buttons**
-----------------------------------------------------

### **Purpose**

Guide users instead of making them guess.

* * * * *

### **Starter Code -- Add to `index.html`**
```
<section>
  <h3>Try a quick action</h3>
  <button class="chip" data-q="Explain my problem simply">Quick Action 1</button>
  <button class="chip" data-q="Give me advice">Quick Action 2</button>
  <button class="chip" data-q="Summarize this">Quick Action 3</button>
</section>
```

* * * * *

### **Starter Code -- Add to `app.js`**
```
document.querySelectorAll(".chip").forEach(btn2 => {
  btn2.addEventListener("click", () => {
    // TODO (GENIUS):
    // 1. Set input.value to btn2.dataset.q
    // 2. Trigger the main button click
  });
});
```

### **Instructor Prompts While Circulating**

-   "Why would a user click this?"

-   "Is the label clear?"

-   "What happens after the click?"

* * * * *

**Part C: UX Polish Requirements**
----------------------------------

### **Students MUST Add**

-   A clearer placeholder text

-   A loading state message ("Thinking...", "Working...")

-   Output formatting (spacing, readability)

### **Optional (Advanced Students)**

-   Disable button while loading

-   Clear input after submit

* * * * *

**Block 5: UX Walkthrough & Peer Testing**
------------------------------------------

### **Time**

30 minutes

### **Purpose**

Test clarity without explanation.

### **How to Run**

1.  Geniuses swap laptops with another pair

2.  New pair tries to use the app

3.  Original creators must stay silent

4.  Observers note:

    -   Where users hesitate

    -   Where they get confused

### **Debrief Questions**

-   What confused users?

-   What worked?

-   What will you fix tomorrow?

* * * * *

**Assessment**
--------------

### **Formative Assessment**

A genius who did not build the app can:

-   Explain what it does

-   Use it without help

### **Exit Ticket (Written)**

Geniuses complete:

-   "Good UX matters because ___"

-   "One UX change I made today was ___"
