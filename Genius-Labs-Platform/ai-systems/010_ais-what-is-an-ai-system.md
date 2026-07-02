# What Is an AI System? Learning from Data

**Section:** Summer Week 1: AI Systems Foundations

Break AI products into inputs, models, outputs, and risks — and learn how systems learn through supervised and unsupervised approaches.

- **Difficulty:** intermediate
- **Estimated time:** 60 min
- **Labs lesson id:** `ais-what-is-an-ai-system`

---

## AI System or Just Software?

Quick sort — which of these are AI systems, and which are just software?

- A calculator · A spam filter · A playlist recommendation engine · A stopwatch app · A face unlock tool · A website contact form · A chatbot that answers questions · An object detection camera

The pattern: AI systems involve **data, pattern recognition, prediction, or generation**. A calculator follows explicit rules; a spam filter learned patterns from examples.

> An AI system takes in data, processes it using a model or learned pattern, and produces an output such as a prediction, classification, recommendation, or generated result. AI systems are not magic. They are technical systems with inputs, logic, outputs, and tradeoffs.

## Traditional Software vs AI Systems

- Traditional software follows **explicit rules written by humans**: "If password matches, log in."
- AI systems learn patterns from data and make **probabilistic outputs**: "Based on patterns, this image is probably a dog."

## Core Parts of an AI System

1. **Input** — what goes in
2. **Data** — what the system learned from
3. **Model** — the learned patterns
4. **Processing** — how input becomes output
5. **Output** — classification, recommendation, detection, generation, ranking, or prediction
6. **Feedback / evaluation** — how we know it's working
7. **Human oversight** — where people stay in the loop

AI systems are built on data — and **garbage in, garbage out**: missing or biased data affects results.

## Responsible AI Core Ideas

Ethics is not separate from the system. It affects the data chosen, the labels used, the decisions automated, the risks accepted, and the people impacted. The core vocabulary:

**Fairness · Bias · Privacy · Safety · Transparency · Accountability · Human oversight**

Questions technical builders should ask about any system:

- What data does this system need?
- What kind of output is it producing?
- Who is impacted if it is wrong?
- What kind of bias could appear?
- What guardrails or human review might be needed?

## Code-Along: AI System Analyzer

Build a Python program that breaks any AI product into system parts. Create a folder `ai-system-analyzer` and a file `ai_system_analyzer.py`:

```python
# ai_system_analyzer.py
# This program helps a Genius describe the technical parts
# of an AI system and think about possible risks.

print("Welcome to the AI System Analyzer\n")

# Gather information about the AI system
system_name = input("What is the name of the AI system? ")
system_input = input("What kind of input does it use? ")
system_output = input("What kind of output does it produce? ")
system_task = input("What task does it perform (classification, generation, detection, recommendation, etc.)? ")
system_risk = input("What could go wrong if the system fails? ")

# Print a structured summary
print("\n--- AI System Summary ---")
print(f"System Name: {system_name}")
print(f"Input: {system_input}")
print(f"Output: {system_output}")
print(f"Task Type: {system_task}")
print(f"Possible Risk: {system_risk}")

# Add reflection questions
print("\n--- Responsible AI Reflection ---")
print("- What kind of data does this system depend on?")
print("- Who could be impacted if it makes mistakes?")
print("- What kind of human review or guardrail might be needed?")
```

Run it against a real product you use. Even a simple program like this organizes systems thinking — naming the task type, inputs, outputs, and failure cases is real engineering practice.

## How AI Systems Learn: Labeled vs Unlabeled Data

Key vocabulary:

- **Data** — examples the system learns from
- **Label** — the correct answer or category attached to an example
- **Feature** — a part of the data that may help the model notice patterns
- **Training** — the process of learning from many examples
- **Prediction** — what the model says on new data

**Supervised learning** — the model learns from examples *with labels*. It is shown the input and the correct answer (image → "dog"; email → "spam"). Used for spam detection, image classification, sentiment analysis, fraud detection.

**Unsupervised learning** — the model learns from data *without labels*, finding patterns, groups, or structure on its own (grouping similar customer behavior, clustering songs by similarity). Used for customer segmentation, grouping users by behavior, discovering hidden patterns.

Labels are powerful, but they can also be **expensive to create, inconsistent, biased, or incomplete**. And data quality matters as much as model quality: weak data leads to weak learning; biased data leads to biased systems; more data is not always better if it is messy or unfair.

## Code-Along: Learning Data Sorter

```python
# learning_data_sorter.py
# Understand labeled and unlabeled data and connect them
# to supervised and unsupervised learning.

print("Welcome to the Learning Data Sorter\n")

labeled_examples = [
    {"input": "Email: You won a free phone!", "label": "spam"},
    {"input": "Image of a golden retriever", "label": "dog"},
    {"input": "Review: This movie was amazing", "label": "positive"}
]

unlabeled_examples = [
    "Customer purchase history from 500 shoppers",
    "A folder of songs grouped only by listening patterns",
    "Website behavior data with no categories yet"
]

print("--- Supervised Learning Examples (Labeled Data) ---")
for example in labeled_examples:
    print(f"Input: {example['input']}")
    print(f"Label: {example['label']}\n")

print("--- Unsupervised Learning Examples (Unlabeled Data) ---")
for example in unlabeled_examples:
    print(f"Input: {example}\n")

print("--- Reflection ---")
print("Supervised learning uses labeled data to learn known categories or answers.")
print("Unsupervised learning uses unlabeled data to discover patterns or groups.")
```

## Your Turn: Start Your AI System Concept

This begins a mini-project you'll build on all week. Create `my_ai_system.py` describing an AI system idea of your own, including:

- system name
- what kind of data or input it uses
- what kind of output it gives
- what task it performs
- whether it would use supervised learning, unsupervised learning, or both
- one major risk or ethical concern
- one possible guardrail or responsible design choice

Be specific, not generic. Ask yourself: What is the system actually trying to do? Who decides the labels? What kind of bias might show up in the data?

## Check Yourself

1. What is an AI system, and how does it differ from traditional software?
2. What is the difference between supervised and unsupervised learning?
3. Why does data quality matter so much in AI systems?
