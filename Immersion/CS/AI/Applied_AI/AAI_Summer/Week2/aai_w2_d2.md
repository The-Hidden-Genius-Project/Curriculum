<img src="https://github.com/Hgp-GeniusLabs/Curriculum/blob/10734f2c827128dde773ea4f266d154d46977866/Org-Wide/Assets/hgp_logo_original.png" width="150"/>

**Applied Artificial Intelligence (AAI) -- Summer Intensive**
============================================================

**Week 2 - Day 2**
------------------

**User Flows & Product Journeys (Designing How People Actually Use Your Product)**
----------------------------------------------------------------------------------

* * * * *

**Duration**
------------

4 Hours (240 minutes)

* * * * *

**Lesson Overview**
-------------------

Day 2 focuses on **how users move through a product**, from first visit to repeated use. Geniuses learn that great AI products are not "AI everywhere," but **AI in the right moment**. They design user flows, identify friction, and update their product so users always know **what to do next**.

By the end of the day, geniuses will:

-   Map a clear user journey

-   Identify high-value moments for AI

-   Remove unnecessary AI usage

-   Implement a basic multi-step user flow in their app

* * * * *

**Objectives**
--------------

By the end of Day 2, geniuses will be able to:

-   Explain what a **user flow** is

-   Identify entry points, actions, and outcomes in a product

-   Decide where AI adds value vs where it adds friction

-   Update their UI to guide users step-by-step

-   Design for repeat usage, not one-time demos

* * * * *

**Materials**
-------------

-   Laptops with VS Code

-   Week 2 Day 1 project

-   Paper (printer or notebook)

-   Markers or pens

-   Sticky notes

-   Whiteboard / projector

* * * * *

**Standards**
-------------

-   User Experience (UX) Design

-   Systems Thinking

-   Product Design

-   Applied AI Decision-Making

* * * * *

**Lesson Activity**
===================

* * * * *

**Block 1: Icebreaker -- "What Happens Next?"**
----------------------------------------------

### **Time**

20 minutes

### **Purpose**

Build intuition for user flow before naming it.

### **Room Setup**

Geniuses seated facing front.

### **How to Run**

1.  Instructor describes a familiar action:

    > "You open Spotify for the first time."

2.  Ask geniuses:

    -   What's the first thing you see?

    -   What does the app want you to do next?

3.  Write answers on the board in sequence.

Repeat with:

-   Ordering food online

-   Signing up for a new app

### **Key Teaching Line (Say This)**

> "If users don't know what happens next,\
> they leave."

### **Success Looks Like**

-   Geniuses naturally describe **steps**

-   Geniuses notice guidance and defaults

* * * * *

**Block 2: Slides -- User Flows & AI Placement**
-----------------------------------------------

### **Time**

30 minutes

### **Purpose**

Give language and structure to what they already felt.

### **Tool**

Gamma AI or Google Slides

### **Gamma Slide Prompts**

1.  "What is a user flow?"

2.  "Entry → Action → Outcome"

3.  "First-time vs returning users"

4.  "Where AI adds value"

5.  "Where AI adds friction"

6.  "Designing for clarity, not power"

### **Instructor Script (Key Line)**

> "AI should show up\
> exactly when the user needs help ---\
> not before, not after."

* * * * *

**Block 3: Non-Tech Activity -- Product Journey Mapping**
--------------------------------------------------------

### **Time**

45 minutes

### **Purpose**

Visually map how users experience the product.

### **Materials**

-   Paper

-   Sticky notes

-   Markers

### **Instructions to Students**

> "You are not designing screens.\
> You are designing experiences."

### **Steps**

1.  Geniuses work in pairs

2.  On paper, draw a horizontal line

3.  Label these points:

    -   Entry (how user arrives)

    -   First Action

    -   Main Action

    -   Result

    -   Repeat Use

4.  Add sticky notes for:

    -   Confusion

    -   Friction

    -   Where AI helps

### **AI Placement Rule**

Geniuses must answer:

-   Why is AI here?

-   What happens if AI is removed?

### **Debrief Questions**

-   Where does AI feel necessary?

-   Where does it feel forced?

-   What step matters most?

### **Success Looks Like**

-   Students remove AI from at least one step

-   Clear "next action" emerges

* * * * *

**Block 4: Coding Block -- Implementing the User Flow**
------------------------------------------------------

### **Time**

2 Hours

### **Purpose**

Turn journey maps into real UI behavior.

* * * * *

**Part A: Define Flow States**
------------------------------

### **Instructor Setup**

Geniuses open `frontend/app.js`.

### **Starter Code -- Add Flow State**

`let step = "welcome"; // welcome | input | result`

### **Instructor Explanation**

> "Most apps are just state machines.\
> They show different things at different times."

* * * * *

**Part B: Conditional UI Rendering**
------------------------------------

### **Starter Code -- Add to `app.js`**
```
function render() {
  if (step === "welcome") {
    out.textContent = "Welcome! Start by entering a question above.";
  }

  if (step === "input") {
    out.textContent = "Waiting for your input...";
  }

  if (step === "result") {
    // Result will be shown after AI response
  }
}
```

### **Genius Tasks**

-   Call `render()` when the app loads

-   Update `step` when user clicks buttons

* * * * *

**Part C: Control When AI Is Called**
-------------------------------------

### **Purpose**

Prevent unnecessary AI calls.

### **Starter Code -- Modify Button Handler**
```
btn.addEventListener("click", async () => {
  const text = input.value.trim();
  if (!text) return;

  step = "result";
  out.textContent = "Thinking...";

  const data = await callAI(text);

  // TODO (GENIUS):
  // Show result AND explain what the user should do next
});
```

### **Instructor Prompts While Circulating**

-   "What step is the user in right now?"

-   "What should they do next?"

-   "Does AI need to run here?"

* * * * *

**Block 5: Peer Testing -- Follow the Flow**
-------------------------------------------

### **Time**

30 minutes

### **Purpose**

Test if the flow works without explanation.

### **How to Run**

1.  Geniuses swap laptops

2.  New user must complete the flow silently

3.  Observer writes down:

    -   Where user hesitated

    -   Where user asked a question

    -   Where user smiled

### **Debrief Questions**

-   Where did users get stuck?

-   What step needs more guidance?

-   Did AI appear at the right time?

* * * * *

**Assessment**
--------------

### **Product Assessment**

-   App clearly guides user through steps

-   AI only runs when needed

-   User always knows "what's next"

### **Concept Check (Ask Verbally)**

-   What is a user flow?

-   Why not call AI immediately?

-   What makes users return?

* * * * *

**Reflection / Exit Ticket**
----------------------------

Geniuses complete:

-   "My product's main user flow is ___ → ___ → ___."

-   "AI adds the most value at ___."

-   "One place I removed AI today was ___."
