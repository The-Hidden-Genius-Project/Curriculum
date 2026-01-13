<img src="https://github.com/Hgp-GeniusLabs/Curriculum/blob/10734f2c827128dde773ea4f266d154d46977866/Org-Wide/Assets/hgp_logo_original.png" width="150"/>

**Applied Artificial Intelligence (AAI) -- Summer Intensive**
============================================================

**Week 1 - Day 4**
------------------

**From Chatbot to Decision Assistant (Data → Insight → Action)**
----------------------------------------------------------------

* * * * *

**Duration**
------------

4 Hours (240 minutes)

* * * * *

**Lesson Overview**
-------------------

Day 4 teaches geniuses that **Business value comes from decisions, not conversations**. Geniuses transform their AI from a general chatbot into a **data-informed decision assistant** by feeding structured data into prompts and enforcing output structure.

By the end of the day, geniuses will:

-   Feed real data into AI

-   Ask insight-driven questions

-   Receive **patterns, reasons, and recommendations**

-   Control AI output format intentionally

* * * * *

**Objectives**
--------------

By the end of Day 4, geniuses will be able to:

-   Explain the difference between **data** and **insight**

-   Structure prompts that analyze data

-   Build AI responses that include **what happened, why, and what to do**

-   Modify system prompts to enforce output rules

-   Describe AI as a *support tool* for human decisions

* * * * *

**Materials**
-------------

-   Laptops with VS Code

-   Working Day 3 project (AI route functioning)

-   Internet access

-   Whiteboard / markers

-   Printed role cards (optional)

* * * * *

**Standards**
-------------

-   Data Literacy

-   Systems Thinking

-   Responsible AI

-   Applied Decision-Making

* * * * *

**Lesson Activity**
===================

* * * * *

**Block 1: Icebreaker -- "Who Decides?"**
----------------------------------------

### **Time**

20 minutes

### **Purpose**

Clarify AI's role vs human responsibility.

### **Room Setup**

Geniuses standing with space to move.

### **How to Run**

1.  Read a scenario aloud:

    > "Attendance dropped last week. Who decides what to do next?"

2.  Give geniuses 3 options posted on walls:

    -   AI

    -   Human

    -   Both

3.  Geniuses walk to their answer

4.  Ask geniuses to explain *why*

### **Key Teaching Line (Say This Clearly)**

> "AI supports decisions.\
> Humans own decisions."

### **Success Looks Like**

-   Geniuses articulate **shared responsibility**

-   No one says "AI should decide everything"

* * * * *

**Block 2: Slides -- Turning Data Into Insight**
-----------------------------------------------

### **Time**

30 minutes

### **Purpose**

Introduce the **Data → Insight → Action** framework.

### **Tool**

Gamma AI or Google Slides

### **Gamma Slide Prompts**

1.  "What is data?"

2.  "What is an insight?"

3.  "Why data alone isn't enough"

4.  "Insight questions vs chat questions"

5.  "From patterns to decisions"

6.  "AI as an analyst, not a boss"

### **Instructor Script (Key Line)**

> "Data answers *what*.\
> Insight answers *why*.\
> Decisions answer *what next*."

* * * * *

**Block 3: Non-Tech Activity -- Data Role Play**
-----------------------------------------------

### **Time**

30 minutes

### **Purpose**

Physically model how insight is created.

### **Materials**

-   Role cards or sticky notes labeled:

    -   DATA

    -   AI

    -   DECISION MAKER

### **How to Run**

1.  Choose 6--9 geniuses

2.  Assign roles:

    -   Data = reads numbers

    -   AI = summarizes

    -   Decision Maker = asks questions

3.  Give this dataset to "Data" geniuses:

    `Attendance:
    Week 1: 24
    Week 2: 23
    Week 3: 22
    Week 4: 16`

4.  Decision Maker asks:

    -   "What happened?"

    -   "Why might this be happening?"

    -   "What should we do?"

### **Debrief Questions**

-   Could data answer "why" alone?

-   What did AI add?

-   Who made the final call?

### **Success Looks Like**

-   Geniuses understand insight is **interpretation + context**

* * * * *

**Block 4: Coding Block -- Building the Insight Engine**
-------------------------------------------------------

### **Time**

2 Hours

### **Purpose**

Convert the chatbot into a **decision assistant**.

* * * * *

**Part A: Add a Dataset to the Frontend**
-----------------------------------------

### **Instructor Setup**

Have geniuses open `frontend/app.js`.

### **Starter Code -- Add This**
```
// A small dataset the AI will analyze
const dataset = `
Attendance by Week:
Week 1: 24
Week 2: 23
Week 3: 22
Week 4: 16
Notes:
- Week 4 had heavy rain
- Week 4 followed a stipend milestone
`;
```

### **Instructor Explanation**

> "We don't ask AI to guess.\
> We give it context."

* * * * *

**Part B: Send Data + Mode to the Backend**
-------------------------------------------

### **Starter Code -- Update AI Call**
```
async function callAI(message) {
  const res = await fetch("http://127.0.0.1:5000/api/ai", {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({
      message: message,
      dataset: dataset
    })
  });

  return res.json();
}
```

### **Student Task**

-   Ensure dataset is always sent

-   Test that AI responses change when dataset changes

* * * * *

**Part C: Upgrade the Backend Prompt (Insight Rules)**
------------------------------------------------------

### **File: `backend/app.py`**

### **Replace `system_prompt` with This Starter**
```
system_prompt = (
    "You are a BI-style decision assistant.\n"
    "Use the provided data to:\n"
    "1. Describe the main pattern you see\n"
    "2. Suggest 1--2 possible reasons\n"
    "3. Recommend one clear next action\n"
    "Be concise and practical."
)
```

### **Genius TODOs**

-   Improve clarity of instructions

-   Add tone (coach, analyst, supportive)

-   Prevent guessing beyond the data

### **Instructor Prompt Coaching**

Ask geniuses:

-   "What do you want the AI to always do?"

-   "What should it never do?"

* * * * *

**Block 5: Insight Olympics (Game-Based Assessment)**
-----------------------------------------------------

### **Time**

30 minutes

### **Purpose**

Make insight generation competitive and fun.

### **How to Run**

1.  Each team runs the same question:

    > "What is happening and what should we do next?"

2.  Teams paste AI output on the board or shared doc

3.  Class votes on:

    -   🥇 Best Pattern Recognition

    -   🥈 Best Explanation

    -   🥉 Best Recommendation

### **Rules**

-   Must reference data

-   No vague advice

-   Must include a clear action

### **Success Looks Like**

-   Geniuses debate quality of insights

-   Geniuses critique AI output thoughtfully

* * * * *

**Assessment**
--------------

### **Technical Check**

-   AI response includes:

    -   Pattern

    -   Reason

    -   Recommendation

### **Concept Check (Ask Verbally)**

-   What's the difference between data and insight?

-   Why is structure important in prompts?

-   Can AI be wrong?

* * * * *

**Reflection / Exit Ticket**
----------------------------

Geniuses complete:

-   "AI helped me see ___ in the data."

-   "One decision this AI could help with is ___."

-   "One thing AI should NOT decide is ___."
