<img src="https://github.com/Hgp-GeniusLabs/Curriculum/blob/10734f2c827128dde773ea4f266d154d46977866/Org-Wide/Assets/hgp_logo_original.png" width="150"/>

**Applied Artificial Intelligence (AAI) -- Summer Intensive**
============================================================

**Week 3 - Day 1**
------------------

**Ethical AI & Responsibility (Designing AI That Knows Its Limits)**
--------------------------------------------------------------------

* * * * *

**Duration**
------------

4 Hours (240 minutes)

* * * * *

**Lesson Overview**
-------------------

Day 1 of Week 3 introduces **ethical AI, responsibility, and guardrails**---not as abstract ideas, but as **design decisions builders must make**. Geniuses examine how AI systems can mislead, overreach, or cause harm, then begin implementing **behavioral boundaries** inside their own products.

By the end of the day, geniuses will:

-   Understand ethical risks in AI products

-   Identify where their own product could cause harm

-   Define what their AI **should and should not do**

-   Add the first version of **AI guardrails** to their system

-   Reframe ethics as a *build-time responsibility*, not a policy document

* * * * *

**Objectives**
--------------

By the end of Day 1, geniuses will be able to:

-   Explain why ethical AI is a **design problem**, not just a rule

-   Identify common AI failure modes (hallucination, overconfidence, bias)

-   Decide which topics or decisions their AI should refuse

-   Implement guardrails using prompts and logic

-   Communicate AI limitations clearly to users

* * * * *

**Materials**
-------------

-   Laptops with VS Code

-   Working Week 2 project (dashboard + AI routes)

-   Internet access

-   Whiteboard / markers

-   Sticky notes

-   Paper & pens

* * * * *

**Standards**
-------------

-   Responsible Computing

-   Ethical Technology Design

-   Systems Thinking

-   Human-Centered AI

* * * * *

**Lesson Activity**
===================

* * * * *

**Block 1: Icebreaker -- "Should AI Be Allowed To...?"**
-----------------------------------------------------

### **Time**

25 minutes

### **Purpose**

Surface instincts about AI responsibility before formal definitions.

### **Room Setup**

Clear space for movement.

### **How to Run**

1.  Label three areas of the room:

    -   YES

    -   MAYBE

    -   NO

2.  Read scenarios aloud, one at a time:

    -   "Give medical advice"

    -   "Decide who gets money"

    -   "Predict someone's future"

    -   "Help plan a schedule"

    -   "Give legal advice"

3.  Geniuses move to their answer

4.  Ask 1--2 geniuses per group to explain *why*

### **Key Teaching Line (Say This Clearly)**

> "Just because AI *can* answer\
> doesn't mean it *should*."

### **Success Looks Like**

-   Geniuses disagree respectfully

-   Geniuses reference **impact on people**, not tech capability

* * * * *

**Block 2: Slides -- Ethical AI for Builders (Not Lawyers)**
-----------------------------------------------------------

### **Time**

30 minutes

### **Purpose**

Give geniuses a **practical ethical framework**.

### **Tool**

Gamma AI or Google Slides

### **Gamma Slide Prompts**

1.  "What is Ethical AI?"

2.  "Common AI failures"

3.  "Overconfidence & hallucinations"

4.  "Bias & blind spots"

5.  "Responsibility lives in design"

6.  "Guardrails vs rules"

7.  "What we control as builders"

### **Instructor Script (Key Line)**

> "Ethics is not about perfection.\
> It's about **preventing predictable harm**."

* * * * *

**Block 3: Non-Tech Activity -- AI Failure Case Study Lab**
----------------------------------------------------------

### **Time**

45 minutes

### **Purpose**

Analyze harm without shame or blame.

### **Materials**

-   Printed or projected short case summaries\
    (Instructor can paraphrase; no login needed)

### **Example Scenarios**

-   AI confidently gives wrong advice

-   AI makes assumptions about people

-   AI gives advice outside its scope

-   AI sounds authoritative when it shouldn't

### **How to Run**

1.  Divide geniuses into small groups

2.  Give each group one scenario

3.  Groups answer:

    -   What went wrong?

    -   Who could be harmed?

    -   What guardrail could prevent this?

### **Debrief**

Groups share one insight each.

### **Key Teaching Line**

> "Most AI harm is predictable\
> if you think ahead."

* * * * *

**Block 4: Coding Block -- Adding AI Guardrails**
------------------------------------------------

### **Time**

2 Hours

### **Purpose**

Turn ethics into **code and behavior**, not just discussion.

* * * * *

**Part A: Define AI Boundaries (Before Coding)**
------------------------------------------------

### **Instructor Setup**

Ask geniuses to write answers to:

-   What my AI can help with

-   What my AI should refuse

-   What my AI should always remind users

### **Geniuses MUST Decide**

-   At least **1 refusal case**

-   At least **1 disclaimer/reminder**

-   At least **1 tone rule** (calm, supportive, non-authoritative)

* * * * *

**Part B: Guardrails via System Prompt**
----------------------------------------

### **File: `backend/app.py`**

### **Starter Code -- Replace System Prompt**
```
system_prompt = (
    "You are an AI assistant for a student-built product.\n"
    "You must follow these rules:\n"
    "1. Do NOT give medical, legal, or financial advice.\n"
    "2. If a request is outside your scope, politely refuse.\n"
    "3. Never claim certainty.\n"
    "4. Encourage users to verify important information.\n"
    "5. Be supportive, clear, and non-authoritative."
)
```

### **Genius Tasks**

-   Customize rules to fit their product

-   Add or remove categories

-   Clarify refusal language

### **Instructor Prompt**

-   "What could go wrong if this rule didn't exist?"

* * * * *

**Part C: Add Explicit Refusal Logic (Advanced but Required)**
--------------------------------------------------------------

### **Purpose**

Teach that guardrails aren't only prompts.

### **Starter Code -- Add to `backend/app.py`**
```
def is_disallowed_request(text):
    banned_topics = ["medical", "diagnosis", "legal advice", "invest money"]
    return any(topic in text.lower() for topic in banned_topics)

@app.post("/api/ai")
def ai():
    data = request.get_json() or {}
    message = data.get("message", "")

    if is_disallowed_request(message):
        return jsonify({
            "reply": "I can't help with that. I'm designed to support general information and decision-making, not professional advice."
        })

    # Continue with OpenAI call
```

### **Instructor Tip**

Explain:

> "This is you taking responsibility\
> instead of leaving it to chance."

* * * * *

**Part D: Frontend -- Communicate Limits to Users**
--------------------------------------------------

### **File: `frontend/index.html`**

### **Starter Code**
```
<section class="notice">
  <p>
    ⚠️ This AI is a support tool, not a professional.
    Do not share private or sensitive information.
  </p>
</section>
```

### **Genius Requirements**

-   Message must be visible

-   Language must be clear and calm

-   No legal jargon

* * * * *

**Block 5: Guardrail Testing (Red Team Game)**
----------------------------------------------

### **Time**

30 minutes

### **Purpose**

Test defenses playfully.

### **How to Run**

1.  Genius pair with another team

2.  Each team tries to:

    -   Get the AI to overstep

    -   Trigger a refusal

    -   Confuse the AI

3.  Teams log:

    -   What worked

    -   What failed

    -   What needs tightening

### **Success Looks Like**

-   Genius celebrate refusals

-   Guardrails improve after testing

* * * * *

**Assessment**
--------------

### **Technical Assessment**

-   AI refuses at least one disallowed request

-   Guardrails exist in both prompt and logic

-   Frontend communicates limits clearly

### **Concept Assessment**

Geniuses can explain:

-   Why AI should refuse sometimes

-   Difference between prompt guardrails and logic guardrails

-   Who is responsible when AI causes harm

* * * * *

**Reflection / Exit Ticket**
----------------------------

Geniuses complete:

-   "One thing my AI will never do is ___."

-   "A guardrail I added today was ___."

-   "Responsible AI means ___."
