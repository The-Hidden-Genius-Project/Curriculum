<img src="https://github.com/Hgp-GeniusLabs/Curriculum/blob/10734f2c827128dde773ea4f266d154d46977866/Org-Wide/Assets/hgp_logo_original.png" width="150"/>

**Applied Artificial Intelligence (AAI) -- Summer Intensive**
============================================================

**Week 2 - Day 5**
------------------

**Dashboards, Decision Stories & Demo Day (Make Insight Visible)**
------------------------------------------------------------------

* * * * *

**Duration**
------------

4 Hours (240 minutes)

* * * * *

**Lesson Overview**
-------------------

Day 5 completes Week 2 by transforming AI insights into **clear, visual dashboards** and teaching geniuses how to **tell a decision story**. Geniuses add a simple dashboard view to their product, connect it to their data workflow, and present a **Week 2 product demo** focused on clarity, value, and trust.

By the end of the day, geniuses will:

-   Visualize data and AI insights

-   Design dashboards for decision-makers (not developers)

-   Explain insights visually and verbally

-   Demo a more mature, SaaS-style AI product

* * * * *

**Objectives**
--------------

By the end of Day 5, geniuses will be able to:

-   Explain what a dashboard is and why it matters

-   Identify which metrics belong on a dashboard

-   Build a basic dashboard view using HTML/CSS/JS

-   Display AI-generated insights alongside data

-   Present a clear, non-technical product demo

* * * * *

**Materials**
-------------

-   Laptops with VS Code

-   Completed Week 2 Day 4 project

-   Internet access

-   Projector / screen

-   Sticky notes

-   Whiteboard / markers

-   Timer

* * * * *

**Standards**
-------------

-   Data Visualization

-   Product Communication

-   Applied AI & Decision Support

-   Responsible Technology Design

* * * * *

**Lesson Activity**
===================

* * * * *

**Block 1: Icebreaker -- "What Would You Look At First?"**
---------------------------------------------------------

### **Time**

20 minutes

### **Purpose**

Build intuition for **decision-focused dashboards**.

### **Room Setup**

Geniuses seated facing front.

### **How to Run**

1.  Write on the board:
   ```
    Attendance
    Engagement
    Revenue
    Satisfaction
    ```

3.  Ask:

    -   "If you had 10 seconds, which would you look at first?"

4.  Geniuses raise hands and explain *why*.

### **Key Teaching Line (Say This Clearly)**

> "Dashboards are about priority, not completeness."

### **Success Looks Like**

-   Geniuses justify metric choices

-   Geniuses realize not all data is equal

* * * * *

**Block 2: Slides -- Dashboards for Decisions**
----------------------------------------------

### **Time**

30 minutes

### **Purpose**

Teach dashboard principles before building.

### **Tool**

Gamma AI or Google Slides

### **Gamma Slide Prompts**

1.  "What is a dashboard?"

2.  "Dashboards vs reports"

3.  "Metrics vs insights"

4.  "Designing for executives"

5.  "What not to show"

6.  "Trust through clarity"

### **Instructor Script (Key Line)**

> "If everything is highlighted,\
> nothing is highlighted."

* * * * *

**Block 3: Non-Tech Activity -- Dashboard Design Studio**
--------------------------------------------------------

### **Time**

45 minutes

### **Purpose**

Design before coding.

### **Materials**

-   Paper

-   Markers

### **Instructions to Students**

> "Your dashboard must answer ONE question well."

### **Steps**

1.  Geniuses draw a rectangle (the screen)

2.  Inside, they place:

    -   One main metric

    -   One supporting metric

    -   One AI insight

3.  Label:

    -   What decision this supports

    -   Who this is for

### **Rules**

-   Max **3 metrics**

-   Insight must be readable in **one sentence**

### **Peer Feedback**

Partners ask:

-   "What decision does this support?"

-   "What would I do next?"

### **Success Looks Like**

-   Minimal layouts

-   Clear hierarchy

* * * * *

**Block 4: Coding Block -- Build the Dashboard View**
----------------------------------------------------

### **Time**

2 Hours

### **Purpose**

Turn insight pipelines into a **visual decision tool**.

* * * * *

**Part A: Add a Dashboard Section**
-----------------------------------

### **File: `frontend/index.html`**

### **Starter Code**
```
<section class="dashboard">
  <h2>Decision Dashboard</h2>

  <div class="metric">
    <h3>Main Metric</h3>
    <p id="mainMetric">TODO: show key number</p>
  </div>

  <div class="metric">
    <h3>Supporting Metric</h3>
    <p id="supportMetric">TODO: show secondary number</p>
  </div>

  <div class="insight">
    <h3>AI Insight</h3>
    <p id="aiInsight">TODO: show AI-generated insight</p>
  </div>
</section>
```

* * * * *

**Part B: Populate Metrics from Data**
--------------------------------------

### **File: `frontend/app.js`**
```
// Example: derive metrics from dataset
const mainMetricEl = document.getElementById("mainMetric");
const supportMetricEl = document.getElementById("supportMetric");

function calculateMetrics(dataset) {
  // TODO (GENIUS):
  // 1. Compute the most recent value
  // 2. Compute change from previous period
  return {
    main: "TODO",
    support: "TODO"
  };
}

// After dataset loads:
const metrics = calculateMetrics(dataset);
mainMetricEl.textContent = metrics.main;
supportMetricEl.textContent = metrics.support;
```

### **Instructor Prompt**

-   "What number would make someone act?"

* * * * *

**Part C: Display AI Insight from Backend**
-------------------------------------------

### **File: `frontend/app.js`**
```
const aiInsightEl = document.getElementById("aiInsight");

// After analyzeData() call:
const result = await analyzeData("Summarize key insight and next action");

// TODO (GENIUS):
// Set aiInsightEl.textContent to the insight
```

### **Genius Requirements**

-   Insight must:

    -   Reference data

    -   Suggest an action

    -   Avoid speculation

* * * * *

**Part D: Visual Polish (Required)**
------------------------------------

Geniuses must:

-   Add spacing and alignment

-   Use headings clearly

-   Avoid walls of text

-   Make dashboard readable from **6 feet away**

Instructor says:

> "If it can't be scanned, it can't be trusted."

* * * * *

**Block 5: Week 2 Demo Day**
----------------------------

### **Time**

45 minutes

### **Purpose**

Practice communicating value.

* * * * *

**Demo Format (3 Minutes Per Team)**
------------------------------------

Teams MUST follow this script:

`1\. Product name
2. Who this dashboard is for
3. Decision it supports
4. Main metric shown
5. AI insight and recommendation
6. One improvement planned next`

### **Audience Role**

After each demo, audience answers:

-   "What decision does this help make?"

-   "Would you trust this?"

* * * * *

**Assessment**
--------------

### **Product Assessment**

-   Dashboard displays key metrics

-   AI insight is visible and useful

-   Product tells a clear decision story

### **Concept Assessment**

Geniuses can explain:

-   Why dashboards exist

-   Why fewer metrics are better

-   How AI supports---not replaces---decision-makers

* * * * *

**Reflection / Exit Ticket**
----------------------------

Geniuses complete:

-   "Dashboards matter because ___."

-   "One metric I removed today was ___."

-   "One decision my product supports is ___."
