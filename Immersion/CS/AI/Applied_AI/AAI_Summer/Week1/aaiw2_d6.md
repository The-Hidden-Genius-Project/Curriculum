# Guided Practice: AI Problem Pitch Battle

## Project Name

**Customer Problem Explorer: Pitch Battle Edition**

## Vibe

Today you are not just coding.

You are acting like:

* a founder
* a product designer
* an AI advisor
* an ethics reviewer
* and a Shark Tank contestant

Your mission is to take a real customer problem and use AI to help turn it into a stronger product idea.

---

# What We Are Building

You will build a Python script that asks your team:

1. Who is the target user?
2. What problem do they face?
3. Where does the problem happen?
4. What makes the problem messy, funny, serious, or difficult?

Then the script sends your idea to AI and gets back:

1. A clearer problem statement
2. Why the problem matters
3. Whether AI is a strong fit
4. One ethical concern
5. One product idea
6. A 30-second pitch
7. A “level-up” feature idea

---

# Class Challenge

You and your partner are trying to create the strongest AI product idea in the room.

At the end, teams will share:

* their target user
* their problem
* their AI product idea
* their ethical concern
* their 30-second pitch

The class will vote on:

* Most useful idea
* Most creative idea
* Best ethical thinking
* Best pitch

---

# No-Stress Setup

You do **not** need:

* npm
* dotenv
* a `.env` file
* `python-dotenv`
* the OpenAI Python package

You only need:

* Python
* VS Code
* one file
* your OpenAI API key pasted into the terminal when the program asks for it

---

# Step 1: Create the Project Folder

In VS Code terminal:

```bash
mkdir customer-problem-explorer
cd customer-problem-explorer
code .
```

Create a new file called:

```bash
customer_problem_explorer.py
```

---

# Step 2: Copy This Code

```python
# customer_problem_explorer.py
# Applied AI Week 1 Day 2
# Customer Problem Explorer: Pitch Battle Edition
# No dotenv. No npm. No extra packages.

import json
import urllib.request
import urllib.error
from getpass import getpass

print("\n===================================")
print(" AI CUSTOMER PROBLEM PITCH BATTLE ")
print("===================================\n")

print("Your team will turn a real problem into an AI product idea.\n")

# Hidden key input
api_key = getpass("Paste your OpenAI API key here. It will stay hidden: ")

print("\nNow build your idea.\n")

team_name = input("Team name: ")
target_user = input("Who is your target user? ")
pain_point = input("What problem do they face? ")
context = input("Where or when does this problem happen? ")
twist = input("What makes this problem difficult, risky, annoying, or funny? ")

prompt = f"""
You are an Applied AI product coach helping students turn real problems into strong AI product ideas.

Team Name: {team_name}
Target User: {target_user}
Pain Point: {pain_point}
Context: {context}
Twist or Challenge: {twist}

Respond in a fun, clear, student-friendly format.

Use this exact structure:

1. Clear Problem Statement
Write one strong sentence that explains the problem.

2. Why This Problem Matters
Explain why people would care about solving this.

3. AI Fit Score
Give a score from 1 to 5.
Then explain whether AI is actually useful here or if a simpler solution might be better.

4. Ethical Red Flag
Name one ethical concern the team should watch out for.

5. Product Direction
Suggest one strong AI-powered product idea.

6. First Feature
Name the first feature the team should build.

7. 30-Second Pitch
Write a short pitch the team could say out loud to the class.

8. Level-Up Idea
Give one creative upgrade that would make the product more exciting.

Keep it practical. Do not make the idea too complicated.
"""

data = {
    "model": "gpt-4.1-mini",
    "input": prompt
}

request = urllib.request.Request(
    "https://api.openai.com/v1/responses",
    data=json.dumps(data).encode("utf-8"),
    headers={
        "Content-Type": "application/json",
        "Authorization": f"Bearer {api_key}"
    }
)

print("\nAI is thinking about your product idea...\n")

try:
    response = urllib.request.urlopen(request)
    result = json.loads(response.read().decode("utf-8"))

    print("\n===================================")
    print(" PRODUCT OPPORTUNITY ANALYSIS ")
    print("===================================\n")

    found_text = False

    for item in result.get("output", []):
        for content in item.get("content", []):
            if content.get("type") == "output_text":
                print(content.get("text"))
                found_text = True

    if not found_text:
        print("The AI responded, but the text was in an unexpected format.")
        print(json.dumps(result, indent=2))

except urllib.error.HTTPError as error:
    print("\nSomething went wrong with the API request.")
    print("Status code:", error.code)
    print(error.read().decode("utf-8"))

except Exception as error:
    print("\nSomething went wrong.")
    print(error)
```

---

# Step 3: Run the Program

In the terminal:

```bash
python3 customer_problem_explorer.py
```

If that does not work, try:

```bash
python customer_problem_explorer.py
```

---

# Step 4: Team Idea Prompts

Use one of these if your team gets stuck.

## School Problems

* Students forget assignments
* Lunch lines are too long
* People do not know what clubs exist
* Students feel nervous asking for help
* Lost items never get found
* Group projects are unfair

## Sports Problems

* Athletes do not know how to train safely
* Players do not understand their stats
* Coaches cannot track everyone’s progress
* Students want better highlight reels
* Teams struggle with communication

## Life Problems

* People waste food at home
* Teens need help budgeting money
* People forget important tasks
* Families struggle to plan meals
* People want safer ways to travel

## Community Problems

* Local events are hard to find
* Small businesses need better promotion
* People do not know where to get resources
* Youth need mentorship
* Job seekers need support

---

# Step 5: Share Out

Each team shares:

1. Team name
2. Target user
3. Problem
4. AI product idea
5. Ethical red flag
6. 30-second pitch

The class votes for:

* Most Useful
* Most Creative
* Best Ethics
* Best Pitch

---

# Bonus Challenge

After your first result, run the program again.

This time, make the problem harder by adding a twist like:

* The user has no WiFi
* The user has low money
* The user is embarrassed to ask for help
* The user speaks another language
* The user has a disability
* The user does not trust AI
* The user is a parent, coach, teacher, or business owner

Then compare both AI responses.

Ask:

* Which idea got better?
* Which idea got worse?
* Did AI understand the problem?
* What did AI miss?
* What would a human designer still need to investigate?

---

# Exit Ticket

Answer these before leaving:

1. What problem did your team explore?
2. Was AI actually a good fit?
3. What ethical concern did your team discover?
4. What is one feature you would build first?
5. What would you ask a real user before building this?
