<img src="https://github.com/Hgp-GeniusLabs/Curriculum/blob/10734f2c827128dde773ea4f266d154d46977866/Org-Wide/Assets/hgp_logo_original.png" width="150"/>

**Applied Artificial Intelligence (AAI) -- Summer Intensive**
============================================================

**Week 1 - Day 1**
------------------

**From Ideas to AI Products (Hello Product Day)**
-------------------------------------------------

* * * * *

**Duration**
------------

4 Hours (240 minutes)

* * * * *

**Lesson Overview**
-------------------

Day 1 transitions students from "learning about AI" to **building AI-powered products**. Geniuses learn what **Applied AI** is, how **modern AI businesses work (SaaS)**, and why AI products are split into **frontend and backend**. By the end of the day, every student will have a **running web app** where a frontend sends data to a Flask backend and receives a response.

This day prioritizes:

-   Confidence

-   Momentum

-   Understanding *why* things are built this way

* * * * *

**Objectives**
--------------

By the end of Day 1, students will be able to:

-   Explain the difference between **AI Systems** and **Applied AI**

-   Describe what a **product** is (not just an app)

-   Explain frontend vs backend in plain language

-   Run a Flask server locally

-   Send data from a webpage to a backend API and receive a response

* * * * *

**Materials**
-------------

-   Laptop for each student (or pair)

-   VS Code installed

-   Python 3 installed

-   Internet access

-   Projector / screen

-   Whiteboard or chart paper

-   Sticky notes

-   Markers

* * * * *

**Standards**
-------------

-   Computational Thinking

-   Systems Thinking

-   Human-Centered Design

-   Responsible Computing (intro)

* * * * *

**Lesson Activity**
===================

* * * * *

**Block 1: Icebreaker -- "Products You Can't Live Without"**
-----------------------------------------------------------

### **Time**

30 minutes

### **Purpose**

Shift student mindset from "apps" to **products that solve real problems**.

### **Room Setup**

-   Clear floor space

-   Tape a straight line on the floor

-   Label one end **"Use Every Day"**

-   Label the other end **"Rarely Use"**

### **What the Instructor Says (Scripted)**

> "Think of one product or app you use.\
> Not one you *like* --- one you actually *use*.\
> Stand on the line where it belongs."

### **How to Run It**

1.  Students line up

2.  Choose **3--5 students** from different spots

3.  Ask each:

    -   What is the product?

    -   What problem does it solve?

    -   What would break in your life if it disappeared?

### **Key Teaching Moment**

Write on the board:

`PRODUCT = PROBLEM SOLVED + REPEATED USE`

Say:

> "People don't fall in love with features.\
> They fall in love with problems disappearing."

### **Success Looks Like**

-   Students talk about **time saved, stress removed, clarity gained**

-   Not "it's cool" or "it looks nice"

* * * * *

**Block 2: Slides -- What Is Applied AI & SaaS?**
------------------------------------------------

### **Time**

30 minutes

### **Purpose**

Give shared language and vision before building.

### **Tool**

Gamma AI (or Google Slides)

### **Gamma Slide Prompts (Paste These)**

1.  "What is Applied Artificial Intelligence (AAI)?"

2.  "AI Systems vs Applied AI"

3.  "What is a Product?"

4.  "What is SaaS?"

5.  "Why most AI ideas fail"

6.  "Data → Insight → Decision"

7.  "What we are building this summer"

### **How to Teach**

-   Do **not** lecture

-   After each slide, ask:

    -   "Where have you seen this in real life?"

    -   "Who benefits when this works?"

### **Instructor Script (Key Line)**

> "Applied AI is not about proving AI is smart.\
> It's about proving AI is useful."

* * * * *

**Block 3: Non-Tech Activity -- Problem Mapping**
------------------------------------------------

### **Time**

45 minutes

### **Purpose**

Identify real-world problems worth building for.

### **Setup (Before Class)**

Create wall sections labeled:

-   School

-   Money

-   Productivity

-   Community

-   Mental Load

### **Materials**

-   Sticky notes

-   Markers

### **Instructions to Students**

> "You are not solving problems yet.\
> You are hunting for pain."

### **How to Run**

1.  Divide students into groups of 3--4

2.  Each group starts at a station

3.  Every **6 minutes**, rotate

4.  At each station, students write:

    -   Something annoying

    -   Something confusing

    -   Something that wastes time

### **Rules**

-   One idea per sticky note

-   No solutions

-   No judging

### **Debrief Questions**

-   Which wall filled fastest?

-   Which problems feel *real*?

-   Which ones affect the most people?

### **Success Looks Like**

-   Walls full of notes

-   Students debating what matters

* * * * *

**Block 4: Coding Block -- Project Setup & First Backend**
---------------------------------------------------------

### **Time**

90 minutes

### **Purpose**

Create the **first technical win** and demystify how products are built.

* * * * *

### **Part A: Environment Setup**

#### **Time**

30 minutes

#### **Instructor Checklist**

-   Confirm Python works:

    `python --version`

-   Confirm VS Code opens

#### **What to Say**

> "If this breaks, that's normal.\
> Breaking things is how builders learn."

#### **Steps (Instructor Does Live, Students Mirror)**

1.  Create folder: `aai-week1`

2.  Inside create:

    -   `backend`

    -   `frontend`

3.  Open entire folder in VS Code

Explain on board:

`Frontend = what users see
Backend = logic, data, AI`

* * * * *

### **Part B: Backend Starter Code (Flask)**

#### **Time**

30 minutes

#### **File: `backend/app.py`**
```
from flask import Flask, request, jsonify

app = Flask(__name__)

@app.get("/api/health")
def health():
    return jsonify({
        "status": "ok",
        "message": "Backend is running!"
    })

@app.post("/api/echo")
def echo():
    data = request.get_json() or {}

    # TODO (GENIUS): extract 'text' from data
    text = ""

    # TODO (GENIUS): return the text AND its length
    return jsonify({
        "received": text,
        "length": 0
    })

if __name__ == "__main__":
    app.run(debug=True, port=5000)
```

#### **What Students Must Figure Out**

-   How to get data from JSON

-   How to calculate string length

#### **Run Backend**

`cd backend
python app.py`

Instructor says:

> "If you see 'Running on http://127.0.0.1:5000', you won."

* * * * *

### **Part C: Frontend Starter Code**

#### **Time**

30 minutes

#### **File: `frontend/index.html`**
```
<!doctype html>
<html>
<head>
  <meta charset="utf-8" />
  <title>AAI Week 1</title>
</head>
<body>
  <h1>My First AI Product</h1>

  <p id="status">Checking backend...</p>

  <input id="input" placeholder="Type something..." />
  <button id="btn">Send</button>

  <pre id="out"></pre>

  <script src="app.js"></script>
</body>
</html>
```

#### **File: `frontend/app.js`**
```
const statusEl = document.getElementById("status");
const input = document.getElementById("input");
const btn = document.getElementById("btn");
const out = document.getElementById("out");

async function checkHealth() {
  // TODO (GENIUS): fetch http://127.0.0.1:5000/api/health
  // TODO (GENIUS): update statusEl with backend message
}

async function sendEcho(text) {
  // TODO (GENIUS): POST JSON { text } to /api/echo
}

btn.addEventListener("click", async () => {
  const text = input.value.trim();
  if (!text) return;

  out.textContent = "Sending...";
  const data = await sendEcho(text);

  // TODO (GENIUS): show backend response
});

checkHealth();
```

#### **How Students Test**

-   Open `frontend/index.html` in browser

-   Type text

-   See response

### **Common Issues & Fixes**

-   ❌ "Nothing happens" → backend not running

-   ❌ CORS error → ensure correct URL

-   ❌ JSON error → check `Content-Type`

* * * * *

**Block 5: Assessment & Reflection**
------------------------------------

### **Time**

20 minutes

### **Assessment (Verbal)**

Ask:

-   What does the frontend do?

-   What does the backend do?

-   Why don't we put everything in one file?

### **Written Exit Ticket**

Students complete:

-   "A product needs a backend because ___"

-   "The frontend is responsible for ___"

### **Success Looks Like**

-   Students explain concepts in **their own words**

-   Not memorized definitions

* * * * *
