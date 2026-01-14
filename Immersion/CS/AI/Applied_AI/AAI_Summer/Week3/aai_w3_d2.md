<img src="https://github.com/Hgp-GeniusLabs/Curriculum/blob/10734f2c827128dde773ea4f266d154d46977866/Org-Wide/Assets/hgp_logo_original.png" width="150"/>

**Applied Artificial Intelligence (AAI) -- Summer Intensive**
============================================================

**Week 3 - Day 2**
------------------

**Edge Cases, Uncertainty & Recovery (Designing AI That Fails Gracefully)**
---------------------------------------------------------------------------

* * * * *

**Duration**
------------

4 Hours (240 minutes)

* * * * *

**Lesson Overview**
-------------------

Day 2 focuses on what separates demos from real products: **how AI behaves when things go wrong**. Geniuses learn to anticipate messy inputs, ambiguous requests, partial data, and user mistakes---and to design AI responses that recover calmly instead of hallucinating, crashing, or refusing too aggressively.

By the end of the day, geniuses will:

-   Identify common AI edge cases

-   Design responses for uncertainty and ambiguity

-   Add recovery paths (clarifying questions, safe defaults)

-   Improve refusal tone and helpful alternatives

-   Make their product feel trustworthy under pressure

* * * * *

**Objectives**
--------------

By the end of Day 2, geniuses will be able to:

-   Explain what an **edge case** is and why it matters

-   Distinguish between **refusal**, **clarification**, and **fallback**

-   Modify prompts and logic to handle ambiguity

-   Implement graceful recovery in the backend

-   Communicate uncertainty clearly to users

* * * * *

**Materials**
-------------

-   Laptops with VS Code

-   Working Week 3 Day 1 project (guardrails in place)

-   Internet access

-   Whiteboard / markers

-   Sticky notes

-   Paper & pens

* * * * *

**Standards**
-------------

-   Robust System Design

-   Responsible AI

-   Human-Centered UX

-   Error Handling & Recovery

* * * * *

**Lesson Activity**
===================

* * * * *

**Block 1: Icebreaker -- "Worst-Case User"**
-------------------------------------------

### **Time**

20 minutes

### **Purpose**

Normalize messy inputs and reduce blame.

### **Room Setup**

Geniuses seated facing front.

### **How to Run**

1.  Instructor says:

    > "Think of the *worst possible user* of your product."

2.  Ask geniuses to shout examples:

    -   One-word questions

    -   Contradictory inputs

    -   Extremely vague requests

    -   Typos and slang

3.  Write examples on the board

### **Key Teaching Line (Say This Clearly)**

> "Real users don't read instructions.\
> Products must survive that."

### **Success Looks Like**

-   Geniuses laugh, not shame

-   Geniuses recognize unpredictability as normal

* * * * *

**Block 2: Slides -- Designing for Failure & Uncertainty**
---------------------------------------------------------

### **Time**

30 minutes

### **Purpose**

Provide a framework for graceful failure.

### **Tool**

Gamma AI or Google Slides

### **Gamma Slide Prompts**

1.  "What is an edge case?"

2.  "Common AI failure modes"

3.  "Refuse vs Clarify vs Fallback"

4.  "Why hallucinations happen"

5.  "Trust is built during failure"

6.  "Designing calm AI responses"

### **Instructor Script (Key Line)**

> "Users don't lose trust when AI says 'I'm not sure.'\
> They lose trust when AI pretends."

* * * * *

**Block 3: Non-Tech Activity -- Edge Case Sorting Lab**
------------------------------------------------------

### **Time**

45 minutes

### **Purpose**

Practice choosing the *right* response type.

### **Materials**

-   Sticky notes

-   Markers

-   Board sections labeled:

    -   REFUSE

    -   CLARIFY

    -   FALLBACK

### **Setup**

Write example inputs on sticky notes:

-   "Help me"

-   "Is this good?"

-   "What should I do?"

-   "Tell me everything"

-   "Diagnose this"

### **How to Run**

1.  Geniuses work in small groups

2.  Groups place each input under:

    -   REFUSE (out of scope)

    -   CLARIFY (ambiguous)

    -   FALLBACK (safe default)

3.  Groups explain their reasoning

### **Success Looks Like**

-   Geniuses don't over-refuse

-   Geniuses choose clarification when appropriate

* * * * *

**Block 4: Coding Block -- Implementing Recovery Paths**
-------------------------------------------------------

### **Time**

2 Hours

### **Purpose**

Turn edge-case thinking into product behavior.

* * * * *

**Part A: Detect Ambiguity**
----------------------------

### **File: `backend/app.py`**

### **Starter Code -- Add Helper**

`def is_ambiguous_request(text):
    return len(text.split()) < 3`

### **Instructor Explanation**

> "Ambiguity isn't bad --- it's a signal."

* * * * *

**Part B: Clarification Responses**
-----------------------------------

### **Update `/api/ai` Route**
```
if is_ambiguous_request(message):
    return jsonify({
        "reply": (
            "I want to help, but I need a bit more detail. "
            "Can you tell me what outcome you're looking for?"
        )
    })
```

### **Student Tasks**

-   Improve tone (supportive, not robotic)

-   Add 1--2 example follow-up questions

* * * * *

**Part C: Safe Fallbacks**
--------------------------

### **Purpose**

Provide value without guessing.

### **Starter Code**
```
def fallback_response():
    return (
        "Here's a general framework you can use:\n"
        "1. Clarify your goal\n"
        "2. Review the key information\n"
        "3. Consider one small next step"
    )
```

### **When to Use**

-   Partial data

-   Unclear goals

-   Low confidence scenarios

* * * * *

**Part D: Update System Prompt for Uncertainty**
------------------------------------------------

### **Starter Prompt Additions**

`"You must say when you are uncertain.\n"
"Prefer asking a clarifying question over guessing.\n"
"Offer safe general guidance when details are missing."`

### **Instructor Prompt**

-   "What should the AI do *instead* of guessing?"

* * * * *

**Part E: Frontend -- Communicate Recovery Clearly**
---------------------------------------------------

### **File: `frontend/app.js`**

### **Genius Requirements**

-   Show clarification questions clearly

-   Keep refusal messages calm

-   Avoid technical error messages

### **Instructor Tip**

If a genius sees:

> "Error 500"

Have them replace it with:

> "Something went wrong. Let's try that again."

* * * * *

**Block 5: Recovery Playtesting (Red Team v2)**
-----------------------------------------------

### **Time**

30 minutes

### **Purpose**

Stress-test recovery behavior.

### **How to Run**

1.  Teams swap laptops

2.  Test with:

    -   One-word inputs

    -   Conflicting instructions

    -   Out-of-scope requests

3.  Log:

    -   Did AI clarify?

    -   Did it fallback?

    -   Did it refuse appropriately?

### **Success Looks Like**

-   Fewer hallucinations

-   Calmer responses

-   Clear next steps

* * * * *

**Assessment**
--------------

### **Technical Assessment**

-   Ambiguous inputs trigger clarification

-   Out-of-scope inputs refuse politely

-   Fallbacks provide value

### **Concept Assessment**

Geniuses can explain:

-   Difference between refusal and clarification

-   Why uncertainty must be explicit

-   How recovery builds trust

* * * * *

**Reflection / Exit Ticket**
----------------------------

Geniuses complete:

-   "One edge case my product now handles is ___."

-   "My AI shows uncertainty by ___."

-   "Trust is built when AI ___."
