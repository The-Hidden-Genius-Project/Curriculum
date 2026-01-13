<img src="https://github.com/Hgp-GeniusLabs/Curriculum/blob/10734f2c827128dde773ea4f266d154d46977866/Org-Wide/Assets/hgp_logo_original.png" width="150"/>

**Applied Artificial Intelligence (AAI) -- Summer Intensive**
============================================================

**Week 2 - Day 4**
------------------

**Data Workflows & Insight Pipelines (From Raw Data to Decisions)**
-------------------------------------------------------------------

* * * * *

**Duration**
------------

4 Hours (240 minutes)

* * * * *

**Lesson Overview**
-------------------

Day 4 teaches geniuses that **AI products are powered by data pipelines**, not one-off prompts. Geniuses learn how data flows from **input → processing → insight → action**, and they implement a **repeatable data workflow** inside their product.

By the end of the day, students will:

-   Understand what a **data workflow** is

-   Design a simple insight pipeline

-   Feed structured data into AI intentionally

-   Generate repeatable, explainable insights

-   Prepare their product for dashboards and reporting

* * * * *

**Objectives**
--------------

By the end of Day 4, geniuses will be able to:

-   Explain the difference between **raw data** and **insight**

-   Describe each stage of a data workflow

-   Build a backend route that processes structured data

-   Use AI to analyze data with clear constraints

-   Output insights that lead to action

* * * * *

**Materials**
-------------

-   Laptops with VS Code

-   Working Week 2 Day 3 project

-   Internet access

-   Whiteboard / markers

-   Sticky notes

-   Paper

* * * * *

**Standards**
-------------

-   Data Literacy

-   Systems Thinking

-   Applied AI Development

-   Responsible Decision-Making

* * * * *

**Lesson Activity**
===================

* * * * *

**Block 1: Icebreaker -- "Messy Data, Bad Decisions"**
-----------------------------------------------------

### **Time**

20 minutes

### **Purpose**

Show why structure matters before AI is involved.

### **Room Setup**

Geniuses seated facing front.

### **How to Run**

1.  Write two versions on the board:

**Version A**

`Attendance was down. Some days were weird. Weather maybe?`

**Version B**
```
Week 1: 24
Week 2: 23
Week 3: 22
Week 4: 16
Notes: Heavy rain in Week 4
```

1.  Ask:

    -   Which one helps you decide what to do?

    -   Why?

### **Key Teaching Line (Say This Clearly)**

> "AI can't fix messy thinking.\
> It only amplifies it."

### **Success Looks Like**

-   Geniuses point out clarity, structure, and context

-   Geniuses recognize that AI needs **inputs worth analyzing**

* * * * *

**Block 2: Slides -- Data Workflows in AI Products**
---------------------------------------------------

### **Time**

30 minutes

### **Purpose**

Name the system students are about to build.

### **Tool**

Gamma AI or Google Slides

### **Gamma Slide Prompts**

1.  "What is a data workflow?"

2.  "Raw Data → Processed Data → Insight"

3.  "Why AI needs structure"

4.  "Repeatable vs one-off analysis"

5.  "From insight to decision"

6.  "Preparing for dashboards"

### **Instructor Script (Key Line)**

> "Great AI products don't guess ---\
> they follow pipelines."

* * * * *

**Block 3: Non-Tech Activity -- Insight Pipeline Mapping**
---------------------------------------------------------

### **Time**

45 minutes

### **Purpose**

Design the workflow before coding it.

### **Materials**

-   Paper

-   Markers

-   Sticky notes

### **Instructions to Geniuses**

> "You are designing how insight is created,\
> not just what AI says."

### **Steps**

1.  On paper, draw **four boxes**:

    -   Data In

    -   Cleaning / Organization

    -   Analysis

    -   Action

2.  Geniuses pick **one dataset** their product uses (attendance, survey results, usage logs).

3.  For each box, write:

    -   What goes in?

    -   What changes?

    -   What comes out?

### **Rules**

-   AI can only appear in **Analysis**

-   Humans own **Action**

### **Debrief Questions**

-   Where does data quality matter most?

-   What breaks the pipeline?

-   What step should never be automated?

### **Success Looks Like**

-   Clear separation of steps

-   AI limited to specific stages

* * * * *

**Block 4: Coding Block -- Build the Data Workflow**
---------------------------------------------------

### **Time**

2 Hours

### **Purpose**

Implement a **repeatable insight pipeline** in the product.

* * * * *

**Part A: Define a Structured Dataset**
---------------------------------------

### **Instructor Setup**

Students open `frontend/app.js`.

### **Starter Code -- Add Structured Data**
```
// Structured dataset for analysis
const dataset = {
  metric: "Attendance",
  period: "Weekly",
  values: [
    { week: 1, value: 24 },
    { week: 2, value: 23 },
    { week: 3, value: 22 },
    { week: 4, value: 16 }
  ],
  notes: ["Heavy rain in Week 4", "Stipend milestone before Week 4"]
};
```

### **Instructor Explanation**

> "Structure lets AI reason instead of guessing."

* * * * *

**Part B: Send Dataset to Backend**
-----------------------------------

### **Starter Code -- Update Frontend Workflow Call**
```
async function analyzeData(question) {
  const res = await fetch("http://127.0.0.1:5000/api/analyze", {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({
      dataset: dataset,
      question: question
    })
  });

  return res.json();
}
```

* * * * *

**Part C: Backend -- Analysis Route**
------------------------------------

### **File: `backend/app.py`**
```
@app.post("/api/analyze")
def analyze():
    data = request.get_json() or {}
    dataset = data.get("dataset")
    question = data.get("question", "")

    # TODO (GENIUS): validate dataset structure

    system_prompt = (
        "You are a data analyst.\n"
        "Use ONLY the provided dataset.\n"
        "Your response must include:\n"
        "1. One clear pattern\n"
        "2. One possible explanation\n"
        "3. One recommended action\n"
        "Do not guess beyond the data."
    )

    payload = {
        "model": "gpt-5",
        "input": [
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": f"DATA: {dataset}\nQUESTION: {question}"}
        ]
    }

    # TODO (GENIUS): call OpenAI and extract response

    return jsonify({
        "insight": "TODO: AI-generated insight"
    })
```

* * * * *

**Part D: Frontend -- Display Insight Clearly**
----------------------------------------------

### **Genius Requirements**

-   Label sections:

    -   Pattern

    -   Explanation

    -   Recommendation

-   No wall of text

### **Instructor Prompt**

-   "Could a decision-maker skim this in 10 seconds?"

* * * * *

**Block 5: Insight Quality Check (Peer Review)**
------------------------------------------------

### **Time**

30 minutes

### **Purpose**

Evaluate insight usefulness.

### **How to Run**

1.  Teams swap laptops

2.  Each reviewer answers:

    -   What is the pattern?

    -   What action is suggested?

    -   Do you trust this insight?

### **Debrief Questions**

-   Where did AI overreach?

-   Where was structure helpful?

-   What would improve trust?

* * * * *

**Assessment**
--------------

### **Technical Assessment**

-   Dataset flows from frontend → backend → AI

-   Output follows required structure

### **Concept Assessment**

Geniuses can explain:

-   What a data workflow is

-   Why structure matters before AI

-   Where humans stay in control

* * * * *

**Reflection / Exit Ticket**
----------------------------

Geniuses complete:

-   "A data workflow helps because ___."

-   "AI should never analyze ___."

-   "One decision this pipeline supports is ___."
