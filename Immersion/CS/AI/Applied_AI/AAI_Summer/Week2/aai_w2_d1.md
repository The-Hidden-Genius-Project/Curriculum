<img src="https://github.com/Hgp-GeniusLabs/Curriculum/blob/10734f2c827128dde773ea4f266d154d46977866/Org-Wide/Assets/hgp_logo_original.png" width="150"/>

**Applied Artificial Intelligence (AAI) -- Summer Intensive**
============================================================

**Week 2 - Day 1**
------------------

**Modern AI Products & SaaS Thinking (From Project → Product)**
---------------------------------------------------------------

* * * * *

**Duration**
------------

4 Hours (240 minutes)

* * * * *

**Lesson Overview**
-------------------

Week 2 begins the transition from **mini-project** to **real product thinking**. On Day 1, geniuses learn how modern AI products are structured as **SaaS businesses**, how value is delivered continuously, and how AI features fit into a product ecosystem.

By the end of the day, geniuses will:

-   Reframe their Week 1 project as a **real SaaS product**

-   Identify users, value, and repeat usage

-   Add a **Product Overview section** to their app

-   Begin thinking in terms of **features, not demos**

* * * * *

**Objectives**
--------------

By the end of Day 1, geniuses will be able to:

-   Explain what SaaS means in plain language

-   Identify the **user, value, and repeat action** of their product

-   Distinguish between a "cool AI demo" and a "useful AI product"

-   Add a product overview and onboarding clarity to their UI

-   Describe how AI fits into a broader product system

* * * * *

**Materials**
-------------

-   Laptops with VS Code

-   Completed Week 1 project

-   Internet access

-   Projector

-   Whiteboard / markers

-   Sticky notes

-   Paper & pens

* * * * *

**Standards**
-------------

-   Product & Systems Thinking

-   Applied AI in Business

-   Human-Centered Design

-   Responsible Technology Development

* * * * *

**Lesson Activity**
===================

* * * * *

**Block 1: Icebreaker -- "Would You Pay for This?"**
---------------------------------------------------

### **Time**

20 minutes

### **Purpose**

Introduce **value and sustainability** into product thinking.

### **Room Setup**

Geniuses seated in a circle or rows.

### **How to Run**

1.  Instructor says:

    > "Think about your product from Week 1."

2.  Ask geniuses to stand if they believe:

    -   Someone would use this **once**

    -   Someone would use this **weekly**

    -   Someone would **pay** for this

3.  Geniuses move to areas labeled:

    -   One-Time

    -   Repeat Use

    -   Paid Product

### **Discussion Questions**

-   What makes something worth paying for?

-   What makes people come back?

-   Is AI alone enough?

### **Key Teaching Line**

> "SaaS survives on repeat value, not one-time wow."

* * * * *

**Block 2: Slides -- SaaS + AI Products in the Real World**
----------------------------------------------------------

### **Time**

30 minutes

### **Purpose**

Ground geniuses in modern AI business reality.

### **Tool**

Gamma AI (or Google Slides)

### **Gamma Slide Prompts**

1.  "What is SaaS?"

2.  "How modern AI products make money"

3.  "AI as a feature, not the product"

4.  "User → Value → Repeat Action"

5.  "Why some AI startups fail"

6.  "From demo to durable product"

### **Instructor Script (Say This Clearly)**

> "AI impresses people once.\
> Value brings them back."

* * * * *

**Block 3: Non-Tech Activity -- Product Dissection Lab**
-------------------------------------------------------

### **Time**

40 minutes

### **Purpose**

Analyze real AI products to see how SaaS works.

### **Materials**

-   Whiteboard

-   Sticky notes

### **Products to Reference (No login needed)**

-   ChatGPT (chat.openai.com)

-   Notion AI (screenshots or video)

-   Grammarly (landing page)

-   Spotify (AI recommendations)

### **How to Run**

1.  Split class into small groups

2.  Assign each group a product

3.  Groups answer on sticky notes:

    -   Who is the user?

    -   What problem does it solve?

    -   What makes users come back?

    -   Where does AI help?

### **Debrief**

Groups share findings.

### **Key Teaching Line**

> "Good products hide complexity.\
> Great products hide effort."

* * * * *

**Block 4: Coding Block -- Turn Your Project into a Product**
------------------------------------------------------------

### **Time**

2 Hours

### **Purpose**

Upgrade the Week 1 app from "tool" to "product."

* * * * *

**Part A: Define the Product in the UI**
----------------------------------------

### **Instructor Setup**

Geniuses open:

-   `frontend/index.html`

### **Starter Code -- Add a Product Overview Section**
```
<section class="product-overview">
  <h2>Welcome to <span id="productName">TODO: Product Name</span></h2>

  <p><strong>Who this is for:</strong></p>
  <p id="productUser">TODO: Describe the target user</p>

  <p><strong>The problem we solve:</strong></p>
  <p id="productProblem">TODO: Describe the pain clearly</p>

  <p><strong>How this product helps:</strong></p>
  <p id="productValue">TODO: Explain the value in plain language</p>
</section>
```

### **Genius Tasks**

-   Rename product clearly

-   Remove technical language

-   Write as if explaining to a parent

### **Instructor Prompt**

-   "Would someone understand this in 10 seconds?"

* * * * *

**Part B: Add a First-Time User Onboarding Message**
----------------------------------------------------

### **Purpose**

Teach **onboarding = UX + trust**.

### **Starter Code -- Add to `frontend/app.js`**
```
window.addEventListener("load", () => {
  // TODO (GENIUS):
  // Show a welcome message for first-time users.
  // Explain what the product does and how to start.
});
```

### **Genius Requirements**

-   Friendly tone

-   One clear next step

-   No jargon

* * * * *

**Part C: Feature Thinking (Not Coding Yet)**
---------------------------------------------

### **Time**

30 minutes (inside coding block)

### **Non-Tech Within Tech**

Geniuses pause coding and list:

-   3 features users would want next

-   Which feature uses AI

-   Which feature does NOT need AI

### **Key Teaching Line**

> "Not everything needs AI.\
> That's how good products stay simple."

* * * * *

**Block 5: Assessment -- Product Reality Check**
-----------------------------------------------

### **Time**

30 minutes

### **Peer Review Activity**

Geniuses rotate laptops and answer:

-   Who is this for?

-   What problem does it solve?

-   Why would I come back?

### **Exit Ticket (Written)**

Geniuses complete:

-   "A SaaS product must deliver value by ___"

-   "One feature I want to build next is ___"

-   "AI helps my product by ___"
