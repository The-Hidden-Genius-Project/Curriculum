<img src="https://github.com/Hgp-GeniusLabs/Curriculum/blob/10734f2c827128dde773ea4f266d154d46977866/Org-Wide/Assets/hgp_logo_original.png" width="150"/>

# Lesson Plan: AI Ethics – Would You Trust This Bot?

## **Duration:**
2.5 hours (150 minutes)

## **Lesson Overview:**
In this lesson, geniuses dig into the ethics of AI, exploring the ways automated systems can be fair or unfair, and why it matters. Through a voting activity, a coding simulation of unfair decision rules, and a hiring scenario, geniuses see firsthand the challenges of bias in AI and reflect on how to build more trustworthy systems.

## **Objectives:**
- Understand concepts of fairness, bias, and trust in AI systems.
- Identify unintended unfairness in AI rules and decision-making.
- Experience how rules can hurt or help different groups.
- Practice creating and correcting "job filter" algorithms to improve fairness.

## **Materials:**
- Paper and pencils for voting/game
- Computers with Python and code editor
- Projector/display for discussion and demonstration

## **Standards:**
- ISTE Standards: Digital Citizen, Computational Thinker
- CSTA Standards: 3A-IC-30 (Discuss laws/ethics of computing), 2-AI-09 (Describe impacts of AI)

## **Lesson Activity:**

### 1. **Introduction & Physical Activity: "AI Voting Game" (Time: 30 minutes)**
   - **Objective:** Experience the effect of arbitrary selection rules.
   - Small teams invent a one-rule method for picking the “most trustworthy” person (tallest, coolest shoes, etc.).
   - Class votes; teacher reveals how some rules leave people out unfairly.
   - **Discussion:** Were the rules fair? Who benefited or lost? Did anyone feel excluded? Why do rules matter in AI?

### 2. **Code Along (60 min): Spotting “Unfair” Patterns**
   - **Objective:** Simulate automated decision rules and see bias in code.
   - Walk through this Python example:
     ```python
     users = [
         {"name": "Sam", "age": 17, "hobby": "skate"},
         {"name": "Alex", "age": 16, "hobby": "reading"},
     ]
     for user in users:
         if user['age'] > 16:
             print(f"{user['name']} is team leader")
         else:
             print(f"{user['name']} is not team leader")
     ```
   - Change and discuss rules (e.g., by age, hobby). Who is included/excluded as "leader"?
   - Explore “What if?”: Try silly or unfair rules (e.g., hobby, shoe size).

### 3. **Guided Practice & Mini Project (45 min): AI Hiring**
   - **Objective:** Experience how easily bias can slip into automated systems.
   - Students code a “job filter” (club membership) using a list of applicants and rules.
   - Test rules for bias—find if they unfairly exclude students for silly/unintended reasons.
   - Revise rules to be more fair—how could you check for problems in the future?

### 4. **Share & Reflect (15 min):**
   - **Objective:** Surface real-world consequences and responsibility.
   - How can AI be unintentionally unfair in real life? Who should review/test AI systems for fairness?
   - Discuss in pairs/groups and report out.

## **Assessment:**
- Participation in the voting game and discussion
- Completion and experimentation with the decision rule code
- Mini project: job filter scenario and correction for fairness
- Thoughtful reflection and group sharing

## **Extra Activities:**
- Research a real example of algorithmic bias and present to the class.
- Write a short code “checklist” of fair and unfair rules.
- Brainstorm: What would you look for in a truly fair AI decision process?

## **Reflection / Takeaways:**
- What worked well: Friendly competition and concrete code examples made fairness and bias real.
- Improvements: Encourage deeper real-world thinking; consider news/current events.
- Next time: Have students vote on real policies and discuss different types of bias.
