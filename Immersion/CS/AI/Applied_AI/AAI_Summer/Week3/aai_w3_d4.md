<img src="https://github.com/Hgp-GeniusLabs/Curriculum/blob/10734f2c827128dde773ea4f266d154d46977866/Org-Wide/Assets/hgp_logo_original.png" width="150"/>

**Applied Artificial Intelligence (AAI) -- Summer Intensive**
============================================================

**Week 3 - Day 4**
------------------

**Data Bias & Data Quality (Fixing Problems Before AI Sees Them)**
------------------------------------------------------------------

* * * * *

**Duration**
------------

4 Hours (240 minutes)

* * * * *

**Lesson Overview**
-------------------

Day 4 teaches students that **AI is only as fair and accurate as the data it receives**. Geniuses learn to identify missing data, skewed samples, and misleading metrics---then implement **data validation, transparency notes, and bias-aware prompts** so insights don't overclaim or mislead decision-makers.

By the end of the day, students will:

-   Understand common types of data bias

-   Audit a dataset for gaps and skew

-   Add data-quality checks before AI analysis

-   Adjust prompts to reflect data limitations

-   Communicate uncertainty and confidence levels clearly

* * * * *

**Objectives**
--------------

By the end of Day 4, students will be able to:

-   Explain how biased or incomplete data affects AI outcomes

-   Identify missing groups, time periods, or context in datasets

-   Implement basic data validation in code

-   Constrain AI analysis to the limits of available data

-   Present insights with transparency and caution

* * * * *

**Materials**
-------------

-   Laptops with VS Code

-   Working Week 3 Day 3 project

-   Internet access

-   Whiteboard / markers

-   Sticky notes

-   Paper & pens

* * * * *

**Standards**
-------------

-   Data Literacy & Integrity

-   Ethical & Responsible AI

-   Systems Thinking

-   Decision Transparency

* * * * *

**Lesson Activity**
===================

* * * * *

**Block 1: Icebreaker -- "What's Missing?"**
-------------------------------------------

### **Time**

20 minutes

### **Purpose**

Build instinct for noticing gaps in data.

### **Room Setup**

Students seated facing front.

### **How to Run**

1.  Write on the board:

    `Survey Results:
    - 90% say the app is helpful`

2.  Ask:

    -   Who answered the survey?

    -   Who didn't?

    -   When was it collected?

3.  Reveal:

    -   "Survey was sent only to users who logged in last week."

### **Key Teaching Line (Say This Clearly)**

> "Missing data is still data ---\
> it tells you who isn't represented."

### **Success Looks Like**

-   Students question representativeness

-   Students ask about scope and timing

* * * * *

**Block 2: Slides -- Types of Data Bias**
----------------------------------------

### **Time**

30 minutes

### **Purpose**

Name the problems students are about to fix.

### **Tool**

Gamma AI or Google Slides

### **Gamma Slide Prompts**

1.  "What is data bias?"

2.  "Sampling bias"

3.  "Historical bias"

4.  "Missing data & blind spots"

5.  "Small datasets & overconfidence"

6.  "Why AI overclaims with weak data"

### **Instructor Script (Key Line)**

> "Bad data doesn't just give wrong answers ---\
> it gives confident wrong answers."

* * * * *

**Block 3: Non-Tech Activity -- Dataset Audit Lab**
--------------------------------------------------

### **Time**

45 minutes

### **Purpose**

Practice auditing before coding.

### **Materials**

-   Paper

-   Markers

### **Instructions to Students**

> "Pretend you are responsible for this dataset\
> before it reaches the AI."

### **Steps**

1.  Students choose a dataset their product uses

2.  Draw four columns:

    -   Who is included?

    -   Who is missing?

    -   What time period?

    -   What context is missing?

3.  Answer honestly---even if uncomfortable

### **Debrief Questions**

-   Would you trust decisions from this data?

-   What warnings should users see?

-   What would improve confidence?

### **Success Looks Like**

-   Students identify **limits**, not just features

-   Students resist "AI will fix it" thinking

* * * * *

**Block 4: Coding Block -- Data Quality Safeguards**
---------------------------------------------------

### **Time**

2 Hours

### **Purpose**

Turn audits into **real system behavior**.

* * * * *

**Part A: Validate Dataset Structure**
--------------------------------------

### **File: `backend/app.py`**

### **Starter Code -- Data Validator**

`def validate_dataset(dataset):
    required_keys = ["metric", "period", "values"]
    for key in required_keys:
        if key not in dataset:
            return False, f"Missing key: {key}"

    if len(dataset["values"]) < 3:
        return False, "Not enough data points for reliable insight"

    return True, None`

### **Instructor Explanation**

> "If data isn't ready,\
> AI shouldn't analyze it."

* * * * *

**Part B: Block Analysis on Weak Data**
---------------------------------------

### **Update `/api/analyze` Route**

`is_valid, error = validate_dataset(dataset)

if not is_valid:
    return jsonify({
        "insight": None,
        "warning": error
    })`

### **Student Tasks**

-   Customize validation rules

-   Decide minimum data requirements

* * * * *

**Part C: Bias-Aware Analysis Prompt**
--------------------------------------

### **Starter Prompt Additions**

`"You must consider data limitations.\n"
"If data is incomplete or small, say so clearly.\n"
"Avoid strong conclusions when evidence is weak.\n"
"Use cautious language and note uncertainty."`

### **Instructor Prompt**

-   "What would an honest analyst say here?"

* * * * *

**Part D: Confidence Levels in Output**
---------------------------------------

### **Purpose**

Teach calibrated confidence.

### **Starter Output Format (Explain, Don't Code Heavy)**

`Confidence Level: Low / Medium / High
Reason: Data size, time range, missing groups`

### **Student Requirement**

-   AI output must include a confidence indicator

* * * * *

**Part E: Frontend -- Transparency UI**
--------------------------------------

### **File: `frontend/index.html`**

### **Starter Code**

`<div class="data-warning" id="dataWarning"></div>`

### **File: `frontend/app.js`**

`if (result.warning) {
  document.getElementById("dataWarning").textContent =
    "⚠️ Data limitation: " + result.warning;
}`

### **Instructor Tip**

> "Warnings build trust --- silence breaks it."

* * * * *

**Block 5: Trust Testing (Decision-Maker Role Play)**
-----------------------------------------------------

### **Time**

30 minutes

### **Purpose**

Test if insights feel honest.

### **How to Run**

1.  One student acts as "decision-maker"

2.  Another presents the dashboard + insight

3.  Decision-maker asks:

    -   "How confident is this?"

    -   "What's missing?"

    -   "What should I double-check?"

### **Success Looks Like**

-   Students reference data limits

-   Students don't over-defend AI

* * * * *

**Assessment**
--------------

### **Technical Assessment**

-   Data validation exists

-   Weak data blocks or warns analysis

-   AI outputs include uncertainty

### **Concept Assessment**

Students can explain:

-   How data bias differs from prompt bias

-   Why confidence calibration matters

-   When *not* to use AI insights

* * * * *

**Reflection / Exit Ticket**
----------------------------

Students complete:

-   "One data limitation I identified today was ___."

-   "My AI now warns users when ___."

-   "Trustworthy insight requires ___."
