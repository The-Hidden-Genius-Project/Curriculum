<img src="https://github.com/Hgp-GeniusLabs/Curriculum/blob/10734f2c827128dde773ea4f266d154d46977866/Org-Wide/Assets/hgp_logo_original.png" width="150"/>

**Applied Artificial Intelligence (AAI) -- Summer Intensive**
============================================================

**Week 2 - Day 3**
------------------

**AI Integrations & Productivity Workflows (Beyond the Chatbox)**
-----------------------------------------------------------------

* * * * *

**Duration**
------------

4 Hours (240 minutes)

* * * * *

**Lesson Overview**
-------------------

Day 3 teaches geniuses that most powerful AI products **don't feel like chatbots**. Instead, AI runs **behind the scenes** to summarize, generate structure, suggest next steps, or automate repetitive thinking.

Geniuses add **at least one AI-powered workflow feature** to their product---such as summarization, action-step generation, or structured output---without requiring the user to "chat" naturally.

* * * * *

**Objectives**
--------------

By the end of Day 3, geniuses will be able to:

-   Explain what an **AI workflow** is

-   Identify tasks that are repetitive or cognitively heavy

-   Design AI features that **save time**, not just respond

-   Add a non-chat AI feature to their product

-   Structure AI outputs into predictable formats

* * * * *

**Materials**
-------------

-   Laptops with VS Code

-   Working Week 2 Day 2 project

-   Internet access

-   Whiteboard / markers

-   Sticky notes

-   Timer

* * * * *

**Standards**
-------------

-   Applied AI Design

-   Automation & Systems Thinking

-   Product Engineering

-   Responsible AI Use

* * * * *

**Lesson Activity**
===================

* * * * *

**Block 1: Icebreaker -- "What Do You Hate Doing Repeatedly?"**
--------------------------------------------------------------

### **Time**

20 minutes

### **Purpose**

Surface workflow pain before naming solutions.

### **Room Setup**

Geniuses seated facing front.

### **How to Run**

1.  Instructor asks:

    > "What's something you do over and over that takes mental energy?"

2.  Geniuses shout answers; instructor writes them down:

    -   Writing emails

    -   Summarizing notes

    -   Planning schedules

    -   Figuring out next steps

3.  Ask:

    -   "Does this require creativity?"

    -   "Or structure?"

### **Key Teaching Line (Say This)**

> "AI is best at removing mental friction ---\
> not replacing creativity."

### **Success Looks Like**

-   Geniuses identify **tasks**, not apps

-   Repetition becomes obvious

* * * * *

**Block 2: Slides -- AI Workflows vs AI Chat**
---------------------------------------------

### **Time**

30 minutes

### **Purpose**

Shift mental model from "chat" to "automation."

### **Tool**

Gamma AI or Google Slides

### **Gamma Slide Prompts**

1.  "What is an AI workflow?"

2.  "Chat vs Workflow AI"

3.  "Invisible AI products"

4.  "Structured output beats conversation"

5.  "Time saved = value created"

6.  "Where AI should disappear"

### **Instructor Script (Key Line)**

> "The best AI feature feels like magic\
> because you never notice it."

* * * * *

**Block 3: Non-Tech Activity -- Workflow Breakdown Lab**
-------------------------------------------------------

### **Time**

45 minutes

### **Purpose**

Design a workflow before coding it.

### **Materials**

-   Paper

-   Markers

### **Instructions to Students**

> "Pick one thing your user does often\
> that feels heavy or annoying."

### **Steps**

1.  Geniuses write the task at the top of paper\
    (example: "Prepare for weekly meeting")

2.  Below it, list:

    -   Step 1

    -   Step 2

    -   Step 3

3.  Circle steps that:

    -   Are repetitive

    -   Follow a pattern

    -   Don't require deep creativity

4.  Label:

    -   "AI helps here"

    -   "Human decides here"

### **Debrief Questions**

-   What part should AI handle?

-   What part must remain human?

-   What would "done" look like?

### **Success Looks Like**

-   Geniuses **limit** AI's role

-   Clear start and finish defined

* * * * *

**Block 4: Coding Block -- Build an AI Workflow Feature**
--------------------------------------------------------

### **Time**

2 Hours

### **Purpose**

Implement a **non-chat AI integration**.

* * * * *

**Part A: Choose One Workflow Feature (Required)**
--------------------------------------------------

Geniuses must choose **ONE**:

-   🔹 Summarize text into bullet points

-   🔹 Turn raw notes into action steps

-   🔹 Convert data into recommendations

-   🔹 Generate a structured plan (daily, weekly, etc.)

Instructor says:

> "Choose depth over breadth."

* * * * *

**Part B: Frontend -- Add a Workflow Trigger**
---------------------------------------------

### **File: `frontend/index.html`**

### **Starter Code**
```
<section>
  <h3>AI Workflow Tools</h3>

  <textarea id="workflowInput" placeholder="Paste text or data here..."></textarea>
  <button id="runWorkflow">Run AI Workflow</button>

  <pre id="workflowOutput"></pre>
</section>
```

* * * * *

**Part C: Frontend -- Workflow Logic**
-------------------------------------

### **File: `frontend/app.js`**
```
const workflowBtn = document.getElementById("runWorkflow");
const workflowInput = document.getElementById("workflowInput");
const workflowOutput = document.getElementById("workflowOutput");

workflowBtn.addEventListener("click", async () => {
  const text = workflowInput.value.trim();
  if (!text) return;

  workflowOutput.textContent = "Processing workflow...";

  const res = await fetch("http://127.0.0.1:5000/api/workflow", {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({
      content: text
    })
  });

  const data = await res.json();

  // TODO (GENIUS):
  // Display structured output cleanly
});
```

* * * * *

**Part D: Backend -- Workflow Route**
------------------------------------

### **File: `backend/app.py`**
```
@app.post("/api/workflow")
def workflow():
    data = request.get_json() or {}
    content = data.get("content", "")

    # TODO (GENIUS): validate content

    system_prompt = (
        "You are an AI workflow assistant.\n"
        "Transform the input into a structured, actionable output.\n"
        "Use bullet points and clear headings.\n"
        "Do not ask follow-up questions."
    )

    payload = {
        "model": "gpt-5",
        "input": [
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": content}
        ]
    }

    # TODO (GENIUS): send request to OpenAI
    # TODO (GENIUS): extract output safely

    return jsonify({
        "result": "TODO: structured output"
    })
```

* * * * *

**Instructor Coaching Tips**
----------------------------

Ask while circulating:

-   "Does this save time?"

-   "Is the output predictable?"

-   "Would a user come back for this?"

* * * * *

**Block 5: Workflow Showcase (Speed Demos)**
--------------------------------------------

### **Time**

30 minutes

### **Purpose**

Share patterns and improvements.

### **How to Run**

1.  Each team has **90 seconds**:

    -   What task does your workflow handle?

    -   What does the AI output?

    -   How does it save time?

2.  Audience asks **one question only**

### **Success Looks Like**

-   Less talking about prompts

-   More talking about outcomes

* * * * *

**Assessment**
--------------

### **Technical Check**

-   Workflow route returns structured output

-   Frontend displays output clearly

### **Concept Check**

Ask:

-   Why not use chat for this?

-   What makes a workflow reliable?

-   Where could this break?

* * * * *

**Reflection / Exit Ticket**
----------------------------

Geniuses complete:

-   "My AI workflow replaces ___ minutes of work."

-   "The human still decides ___."

-   "One improvement I want to add is ___."
