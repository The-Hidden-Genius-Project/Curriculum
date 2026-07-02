# Classification Systems and Your First OpenAI API Lab

**Section:** Summer Week 1: AI Systems Foundations

Build a rule-based classifier, then compare it with an AI-powered classifier using the OpenAI API for the first time.

- **Difficulty:** intermediate
- **Estimated time:** 75 min
- **Labs lesson id:** `ais-classification-and-first-api-lab`

---

## How AI Decides Between Categories

Many AI systems exist mainly to decide **what category something belongs to**: spam or not spam, cat or dog, fraud or not fraud, positive or negative, safe or unsafe.

**Classification** means assigning an input to one category out of possible categories. It's everywhere: email spam filters, sentiment analysis, moderation systems, medical screening tools, fraud detection.

How a classifier works:

1. Input comes in
2. The system compares it to patterns learned from data
3. The system predicts the most likely category
4. The output may include a confidence score

Two important distinctions:

- **Classification vs generation** — classification *decides between categories*; generation *creates new content*. Both are AI, but they behave differently.
- **Binary vs multi-class** — binary has two categories (spam / not spam); multi-class has more (dog / cat / bird).

Classifiers look at **features and signals**: in text — words, tone, punctuation; in images — shapes, colors, patterns. And they operate with **uncertainty**: confidence does not always equal correctness. Low-confidence decisions may need caution or human review, and the most dangerous mistakes are harmful **false positives** and **false negatives**.

## Code-Along: Classification Simulator

Build a rule-based spam classifier to understand classification *behavior* (this is a simulation — real classifiers learn patterns from data):

```python
# classification_simulator.py
# Simulates a simple spam classifier using keyword rules.

print("Welcome to the Classification Simulator\n")

message = input("Enter a message to classify: ").lower()

# Define simple spam signal words
spam_keywords = ["free", "win", "gift card", "click now", "urgent", "prize"]

# Count how many spam keywords appear
spam_score = 0
for word in spam_keywords:
    if word in message:
        spam_score += 1

# Make a simple classification decision
if spam_score >= 2:
    classification = "spam"
    confidence = "high"
elif spam_score == 1:
    classification = "possibly spam"
    confidence = "medium"
else:
    classification = "not spam"
    confidence = "low"

print("\n--- Classification Result ---")
print(f"Category: {classification}")
print(f"Confidence: {confidence}")
print(f"Spam Score: {spam_score}")

print("\n--- Reflection ---")
print("This is a rule-based simulation of classification.")
print("Real AI classifiers learn patterns from data instead of using only fixed keywords.")
```

What are the limits of a keyword-only classifier? What messages would break it? ("You're the winner of our science fair!" — spam?)

## Rules vs AI: When Do You Need a Model?

**Rule-based systems** follow explicit human-written logic. They're strong when rules are simple, categories are clear, and behavior must be predictable. They are consistent, fast, transparent — but limited in flexibility.

**AI-powered systems** use a trained model to interpret patterns. They're strong when language is messy, inputs vary, and rigid rules would miss too much. They are flexible and can generalize — but less predictable and need extra trust checks.

Which approach for each task?

- Check whether a password is long enough → **rules**
- Understand whether a paragraph sounds encouraging or negative → **AI**
- Count occurrences of the word "free" → **rules**
- Classify a user message as scheduling, homework, or personal support → **AI** (or both)

## What Is the OpenAI API?

An API lets *your software* send input to a model and receive output — so you can build AI-powered behavior into your own systems. Critically: **the API is not the whole app. It is one part of the app.** You still define the workflow, rules, UI, trust features, and evaluation.

**Structured output matters**: AI output becomes much easier to use when it's organized (category + confidence + explanation), because that makes it connectable to real software.

## Code-Along: Rule-Based vs AI-Powered Classifier

Setup (in VS Code terminal):

```bash
pip install openai python-dotenv
```

Create a `.env` file (never commit this to git):

```
OPENAI_API_KEY=your_key_here
```

```python
# rule_vs_ai_classifier.py
# Compares a rule-based classifier with an OpenAI-powered classifier.

import os
from dotenv import load_dotenv
from openai import OpenAI

# Load environment variables from the .env file
load_dotenv()

# Create OpenAI client
client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

print("Welcome to Rule vs AI Classifier\n")

message = input("Enter a message to classify: ")

# ----------------------------
# Rule-based classification
# ----------------------------
rule_category = "general"
spam_keywords = ["free", "click now", "prize", "urgent", "winner"]

for keyword in spam_keywords:
    if keyword in message.lower():
        rule_category = "spam"
        break

# ----------------------------
# OpenAI-powered classification
# ----------------------------
prompt = f"""
You are a classification system.

Classify the following message into one of these categories:
- spam
- school
- personal
- general

Message:
"{message}"

Return your answer in this exact format:
Category: <one category>
Reason: <short explanation>
"""

response = client.responses.create(
    model="gpt-4.1-mini",
    input=prompt
)

# ----------------------------
# Print results
# ----------------------------
print("\n--- Rule-Based Result ---")
print(f"Category: {rule_category}")

print("\n--- OpenAI Result ---")
print(response.output_text)

print("\n--- Reflection ---")
print("Which system felt more flexible?")
print("Which system felt more predictable?")
print("When would you want to combine both?")
```

Notice how the prompt **constrains the model to specific categories and a fixed output format** — guiding models into structured responses is a core engineering habit.

## Your Turn: Your First API-Powered Mini-Tool

Create `my_api_system.py` — a tool that uses the OpenAI API for one structured task related to your Week 1 system concept: classify a message, sort a request into categories, label a task by urgency, or route a support request. It must include a system name, one user input, one clearly defined task, structured output, and one trust or review note. Keep the scope narrow — small, well-scoped API tasks beat huge vague ideas.

Responsible use of API-based systems: do not assume the model is always right; add review for uncertain cases; think about cost, reliability, and trust.

## Check Yourself

1. What is the difference between binary and multi-class classification?
2. What is the difference between a rule-based system and an AI-powered system?
3. Why is structured output useful when using an API?

## Knowledge check

1. What does a classification system do?
   - [ ] Creates brand-new content from patterns
   - [x] Assigns an input to one category out of possible categories
   - [ ] Stores data in a database
   - [ ] Renders a user interface
   > Classification means deciding what category an input belongs to — like spam vs. not spam.

2. Which task is best handled by simple rules instead of an AI model?
   - [ ] Understanding whether a paragraph sounds encouraging
   - [ ] Classifying messy, varied user messages by intent
   - [x] Checking whether a password is long enough
   - [ ] Summarizing rough notes flexibly
   > Password length is a clear, predictable check — explicit rules are consistent, fast, and transparent for tasks like this.

3. When you use the OpenAI API in an app, what is the API’s role?
   - [ ] It is the entire app
   - [x] It is one component inside a larger system you still have to design
   - [ ] It replaces the need for trust and review features
   - [ ] It guarantees correct answers
   > The API adds a powerful model into your system, but you still define the workflow, rules, UI, trust features, and evaluation.

4. Why do classifiers often output a confidence score?
   - [ ] Because confidence always equals correctness
   - [ ] To make the output longer
   - [x] Because low-confidence decisions may need caution or human review
   - [ ] To hide mistakes from users
   > Classifiers operate with uncertainty — confidence signals when a decision should be double-checked, though confidence does not guarantee correctness.

