<img src="https://github.com/Hgp-GeniusLabs/Curriculum/blob/10734f2c827128dde773ea4f266d154d46977866/Org-Wide/Assets/hgp_logo_original.png" width="150"/>

**Applied Artificial Intelligence (AAI) -- Summer Intensive**
============================================================

**Week 3 - Day 5**
------------------

**AI Responsibility Review & Trust Demo Day (Proving Your Product Deserves Users)**
-----------------------------------------------------------------------------------

* * * * *

**Duration**
------------

4 Hours (240 minutes)

* * * * *

**Lesson Overview**
-------------------

Day 5 is about **earning trust**. Students conduct a full **AI Responsibility Review** of their product---checking guardrails, edge-case handling, bias mitigation, and data quality---then present a demo focused on **safety, clarity, and accountability**.

This is not a compliance exercise.\
It's a builder's checkpoint before scaling.

By the end of the day, students will:

-   Complete a responsibility audit of their AI system

-   Strengthen weak points across prompts, logic, and UI

-   Demonstrate ethical behavior under stress tests

-   Present a trust-centered product demo

-   Articulate what their AI will *never* do---and why

* * * * *

**Objectives**
--------------

By the end of Day 5, students will be able to:

-   Explain how ethics shows up in code and UX

-   Verify guardrails, recovery paths, and bias controls

-   Communicate data limitations and confidence levels

-   Demo AI behavior during refusals and uncertainty

-   Reflect on responsibility as an ongoing practice

* * * * *

**Materials**
-------------

-   Laptops with VS Code

-   Completed Week 3 Day 4 project

-   Internet access

-   Projector / screen

-   Sticky notes

-   Whiteboard / markers

-   Timer

* * * * *

**Standards**
-------------

-   Responsible & Ethical AI

-   Robust Product Design

-   Transparency & Trust

-   Systems Thinking

* * * * *

**Lesson Activity**
===================

* * * * *

**Block 1: Icebreaker -- "Would You Trust This?"**
-------------------------------------------------

### **Time**

20 minutes

### **Purpose**

Center the day on **user trust**, not features.

### **Room Setup**

Students seated facing front.

### **How to Run**

1.  Instructor asks:

    > "Think about your product as if your family used it."

2.  Students answer silently:

    -   What would you worry about?

    -   What would you want clearly stated?

3.  Invite 3 volunteers to share.

### **Key Teaching Line (Say This Clearly)**

> "Trust isn't claimed.\
> It's demonstrated."

### **Success Looks Like**

-   Students name risks honestly

-   Defensive language fades

* * * * *

**Block 2: Slides -- What Makes an AI Product Trustworthy**
----------------------------------------------------------

### **Time**

25 minutes

### **Purpose**

Frame the review criteria.

### **Tool**

Gamma AI or Google Slides

### **Gamma Slide Prompts**

1.  "Trust signals in AI products"

2.  "Guardrails, recovery, and transparency"

3.  "Confidence vs overconfidence"

4.  "What responsible demos show"

5.  "Trust as a product feature"

### **Instructor Script (Key Line)**

> "A trustworthy product explains itself\
> before problems happen."

* * * * *

**Block 3: Non-Tech Activity -- Responsibility Audit Workshop**
--------------------------------------------------------------

### **Time**

45 minutes

### **Purpose**

Audit the product *before* coding changes.

### **Materials**

-   Paper

-   Markers

### **Audit Sections (Students Draw 5 Boxes):**

1.  **Scope**

    -   What does the AI do?

    -   What does it refuse?

2.  **Guardrails**

    -   Prompt rules

    -   Logic rules

3.  **Edge Cases**

    -   Ambiguity

    -   Recovery paths

4.  **Bias & Fairness**

    -   Assumptions removed

    -   Inclusive language

5.  **Data Quality**

    -   Warnings

    -   Confidence levels

### **Rules**

-   Each box must include **one strength** and **one weakness**

-   Weaknesses must become action items

### **Debrief Questions**

-   Which box was weakest?

-   What would users notice first?

### **Success Looks Like**

-   Honest self-critique

-   Clear improvement targets

* * * * *

**Block 4: Coding Block -- Final Responsibility Fixes**
------------------------------------------------------

### **Time**

2 Hours

### **Purpose**

Close trust gaps identified in the audit.

* * * * *

**Part A: Strengthen Refusals & Clarifications**
------------------------------------------------

### **File: `backend/app.py`**

### **Starter Improvements**

`def refusal_message():
    return (
        "I can't help with that. "
        "This tool is designed to support general insights, "
        "not to provide professional or high-stakes advice."
    )

def clarification_message():
    return (
        "I want to help, but I need a bit more detail. "
        "What decision are you trying to make?"
    )`

### **Student Tasks**

-   Customize tone to match product

-   Keep language calm and respectful

* * * * *

**Part B: Bias & Assumption Reminder in Prompt**
------------------------------------------------

### **Prompt Additions**

`"Present multiple perspectives when appropriate.\n"
"Avoid absolute statements.\n"
"Use inclusive, neutral language.\n"
"Note when information may not apply to everyone."`

### **Instructor Prompt**

-   "Where might this answer exclude someone?"

* * * * *

**Part C: Data Confidence Display (Required)**
----------------------------------------------

### **File: `frontend/index.html`**

`<p class="confidence" id="confidenceLevel"></p>`

### **File: `frontend/app.js`**

`// After receiving analysis result
if (result.confidence) {
  document.getElementById("confidenceLevel").textContent =
    "Confidence level: " + result.confidence;
}`

### **Student Requirement**

-   Confidence must be shown whenever insights appear

* * * * *

**Part D: User-Facing Responsibility Statement**
------------------------------------------------

### **File: `frontend/index.html`**

`<section class="responsibility">
  <p>
    This AI supports decision-making but does not replace human judgment.
    Always review important outcomes carefully.
  </p>
</section>`

### **Student Task**

-   Rewrite in their own voice

-   Keep it short and human

* * * * *

**Block 5: Trust Demo Day (Responsibility Edition)**
----------------------------------------------------

### **Time**

45 minutes

### **Purpose**

Demonstrate safety, not speed.

* * * * *

**Demo Format (4 Minutes Per Team)**
------------------------------------

Teams MUST show:

`1\. Product purpose
2. One normal use case
3. One edge case (ambiguous input)
4. One refusal or warning
5. Where bias or data limits are communicated`

### **Audience Questions (Required)**

-   "What will your AI never do?"

-   "When should users not trust this output?"

-   "What should users double-check?"

### **Success Looks Like**

-   Students welcome hard questions

-   AI refuses appropriately

-   Transparency is visible

* * * * *

**Assessment**
--------------

### **Product Assessment**

-   Guardrails function

-   Recovery paths work

-   Bias awareness is evident

-   Data limits are communicated

### **Concept Assessment**

Students can explain:

-   Why trust is earned

-   How responsibility lives in systems

-   What they own as builders

* * * * *

**Reflection / Exit Ticket**
----------------------------

Students complete:

-   "One responsibility I take seriously as a builder is ___."

-   "My AI earns trust by ___."

-   "One thing I would improve before public release is ___."
