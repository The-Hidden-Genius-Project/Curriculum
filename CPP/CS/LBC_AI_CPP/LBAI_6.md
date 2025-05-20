<img src="https://github.com/Hgp-GeniusLabs/Curriculum/blob/10734f2c827128dde773ea4f266d154d46977866/Org-Wide/Assets/hgp_logo_original.png" width="150"/>

# Lesson Plan: AI with Morals—Making Decisions That Matter

## **Duration:**
2.5 hours (150 minutes)

## **Lesson Overview:**
In this lesson, geniuses examine the ethical challenges of automated decisions and the so-called “black box” in AI. Through discussion, coding, and playful experiments, students become AI judges, wrestle with fairness, and debate how decisions are—and should be—made.

## **Objectives:**
- Understand the concept of “black box” AI and accountability.
- Experience how simple AI rules affect fairness in outcomes.
- Discuss the consequences of AI decisions in serious contexts (justice, medicine, news, etc.).
- Practice designing fairer AI decision rules.

## **Materials:**
- Paper and pencils for activity
- Computers with Python and any code editor
- Projector/display for coding and group sharing

## **Standards:**
- ISTE Standards: Digital Citizen, Computational Thinker
- CSTA Standards: 3A-IC-30 (Ethics in computing), 2-AI-09 (Impacts of AI)

## **Lesson Activity:**

### 1. **Introduction & Physical Activity: The AI Judge (Time: 30 minutes)**
   - **Objective:** See firsthand how limited info and rules can cause unfair results.
   - Groups are “robot judges” with only partial facts about students (“likes math,” “forgot homework”). Each group must assign “prizes” or “detentions.”
   - Afterward, discuss: Who got treated unfairly? How did missing info affect decisions? How could it be fixed?
   - Debrief: Compare to real-life AI making legal or medical choices—who’s responsible?

### 2. **Code Along (60 min): AI Decision Simulator**
   - **Objective:** Examine consequences of automated decision rules.
   - Sample code:
     ```python
     students = [
         {"name": "Ben", "grades": "A", "tardy": 0},
         {"name": "Jess", "grades": "C", "tardy": 3},
         {"name": "Rylan", "grades": "B", "tardy": 0},
     ]
     for s in students:
         score = 10
         if s['grades'] == 'A':
             score += 5
         if s['tardy'] > 1:
             score -= 3
         print(s["name"], "final score:", score)
     ```
   - Experiment: Who is favored or punished by these rules? Add or change rules, watch how it affects “winners” and “losers.”

### 3. **Guided Practice & Mini Project (45 min): Rewrite the Rules**
   - **Objective:** Tweak scoring rules to remove bias or unfairness.
   - Each genius adapts the code to make results fairer, or to explain the outcome to the user.
   - Test different data—do any rule sets help or hurt certain students unfairly?
   - Optional: Add a “reason” printout for each verdict.

### 4. **Share & Reflect (15 min):**
   - **Objective:** Spark debate over AI responsibility and explainable decisions.
   - Who should decide the rules for AI? Should an AI be forced to explain its decisions (explainability)?
   - Relate to real-world issues—would you trust an AI judge or doctor? Why or why not?

## **Assessment:**
- Participation in the judge activity and discussion
- Engagement with code, modifying decision rules for fairness
- Reflection on fairness, explainability, and responsible AI decisions

## **Extra Activities:**
- Research a real case where AI made a controversial/high-impact decision.
- Have students propose a new explainability rule—AI must always give its reasoning.
- Brainstorm: What are the biggest dangers and benefits of “black box” algorithms?

## **Reflection / Takeaways:**
- What worked well: Simple scenarios made justice/fairness tangible; code tinkering empowered geniuses to spot and fix bias.
- Improvements: Offer current news stories about AI decisions (justice, healthcare) for connection.
- Next time: Simulate a public “AI trial” or explore tools for transparent/explainable AI.
