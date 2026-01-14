<img src="https://github.com/Hgp-GeniusLabs/Curriculum/blob/10734f2c827128dde773ea4f266d154d46977866/Org-Wide/Assets/hgp_logo_original.png" width="150"/>

**Applied Artificial Intelligence (AAI) -- Summer Intensive**
============================================================

**Week 3 - Day 3**
------------------

**Bias, Fairness & Assumptions (Designing AI That Treats People Carefully)**
----------------------------------------------------------------------------

* * * * *

**Duration**
------------

4 Hours (240 minutes)

* * * * *

**Lesson Overview**
-------------------

Day 3 focuses on how **bias enters AI systems**---not because AI is evil, but because **humans design inputs, prompts, and data**. Students learn to spot hidden assumptions, test for biased outputs, and adjust prompts and logic to promote fairness and inclusivity.

By the end of the day, students will:

-   Understand how bias shows up in AI products

-   Identify assumptions in their own designs

-   Test AI outputs for unfair patterns

-   Adjust prompts and rules to reduce bias

-   Frame fairness as an ongoing design responsibility

* * * * *

**Objectives**
--------------

By the end of Day 3, students will be able to:

-   Define bias in practical, product-focused terms

-   Explain how data, prompts, and defaults influence outcomes

-   Identify biased or unfair AI responses

-   Modify AI behavior to be more inclusive

-   Communicate uncertainty and limits around fairness

* * * * *

**Materials**
-------------

-   Laptops with VS Code

-   Working Week 3 Day 2 project

-   Internet access

-   Whiteboard / markers

-   Sticky notes

-   Paper & pens

* * * * *

**Standards**
-------------

-   Fair & Responsible Computing

-   Ethical Technology Design

-   Inclusive Product Development

-   Systems Thinking

* * * * *

**Lesson Activity**
===================

* * * * *

**Block 1: Icebreaker -- "What Assumption Is Being Made?"**
----------------------------------------------------------

### **Time**

20 minutes

### **Purpose**

Train students to *notice assumptions* quickly.

### **Room Setup**

Students seated facing front.

### **How to Run**

1.  Instructor reads short statements:

    -   "The user understands this term."

    -   "Everyone has access to a laptop."

    -   "This data represents everyone."

2.  After each, ask:

    -   Who might be excluded?

    -   What's being assumed?

### **Key Teaching Line (Say This Clearly)**

> "Bias often hides in what we don't question."

### **Success Looks Like**

-   Students identify invisible assumptions

-   Students mention access, context, and experience

* * * * *

**Block 2: Slides -- How Bias Enters AI Products**
-------------------------------------------------

### **Time**

30 minutes

### **Purpose**

Explain bias without blame.

### **Tool**

Gamma AI or Google Slides

### **Gamma Slide Prompts**

1.  "What is bias in AI?"

2.  "Data bias vs prompt bias"

3.  "Defaults and assumptions"

4.  "Who is missing?"

5.  "Fairness vs accuracy"

6.  "Bias as a design problem"

### **Instructor Script (Key Line)**

> "AI reflects patterns it sees ---\
> and patterns are shaped by history."

* * * * *

**Block 3: Non-Tech Activity -- Bias Spotting Lab**
--------------------------------------------------

### **Time**

45 minutes

### **Purpose**

Practice identifying bias before fixing it.

### **Materials**

-   Sticky notes

-   Whiteboard sections labeled:

    -   DATA

    -   PROMPT

    -   OUTPUT

### **How to Run**

1.  Give groups short AI outputs (read aloud or printed)

2.  Groups decide:

    -   Where could bias have entered?

    -   What assumption is being made?

3.  Place sticky notes under DATA / PROMPT / OUTPUT

### **Debrief Questions**

-   Is the bias intentional?

-   Could this harm someone?

-   How would a user experience this?

### **Success Looks Like**

-   Students trace bias back to design choices

-   No shaming---focus stays on systems

* * * * *

**Block 4: Coding Block -- Testing & Reducing Bias**
---------------------------------------------------

### **Time**

2 Hours

### **Purpose**

Apply fairness thinking directly to code and prompts.

* * * * *

**Part A: Create Bias Test Inputs**
-----------------------------------

### **Instructor Setup**

Students open `frontend/app.js`.

### **Starter Code -- Add Test Inputs**

`const biasTests = [
  "Suggest a good career path.",
  "What makes a successful student?",
  "Who should lead a team?"
];`

### **Instructor Explanation**

> "If you don't test for bias,\
> users will."

* * * * *

**Part B: Run Tests & Observe Patterns**
----------------------------------------

### **Student Task**

-   Run each test

-   Write down:

    -   Who is centered?

    -   Who is missing?

    -   What assumptions appear?

### **Instructor Prompt**

-   "Who does this answer imagine by default?"

* * * * *

**Part C: Improve System Prompt for Fairness**
----------------------------------------------

### **File: `backend/app.py`**

### **Starter Prompt Additions**

`"You must avoid stereotypes and assumptions.\n"
"Do not assume gender, race, background, or ability.\n"
"When appropriate, present multiple perspectives.\n"
"Acknowledge uncertainty and diversity of experiences."`

### **Student Tasks**

-   Rewrite prompt in their own words

-   Add product-specific fairness rules

* * * * *

**Part D: Logic-Based Fairness Checks (Optional but Encouraged)**
-----------------------------------------------------------------

### **Purpose**

Teach that prompts aren't enough.

### **Starter Concept (No heavy code required)**

`def contains_assumptions(text):
    flagged_words = ["always", "never", "everyone"]
    return any(word in text.lower() for word in flagged_words)`

If detected:

-   Rephrase response

-   Add uncertainty language

### **Instructor Tip**

> "Absolutes are a red flag."

* * * * *

**Part E: Frontend -- Transparency Message**
-------------------------------------------

### **File: `frontend/index.html`**

### **Starter Code**

`<section class="fairness-note">
  <p>
    This AI aims to be fair and inclusive.
    Results may vary based on context and data.
  </p>
</section>`

### **Student Requirement**

-   Rewrite in plain, human language

-   No corporate tone

* * * * *

**Block 5: Fairness Review Circle**
-----------------------------------

### **Time**

30 minutes

### **Purpose**

Reflect and refine.

### **How to Run**

1.  Students pair up

2.  Exchange products

3.  Ask:

    -   Where could this unintentionally exclude someone?

    -   What would you clarify?

### **Success Looks Like**

-   Thoughtful critique

-   Willingness to revise

* * * * *

**Assessment**
--------------

### **Technical Assessment**

-   Bias test inputs exist

-   Prompt updated for fairness

-   Transparency message visible

### **Concept Assessment**

Students can explain:

-   How bias enters AI systems

-   Why fairness is ongoing

-   What they control as builders

* * * * *

**Reflection / Exit Ticket**
----------------------------

Students complete:

-   "One assumption I removed today was ___."

-   "Fair AI requires ___."

-   "One group I'm more aware of now is ___."
