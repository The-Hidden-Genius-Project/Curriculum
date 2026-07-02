# Pitching, Demo Story, and Launch Readiness

**Section:** Summer Week 5: Capstone Launch

Turn your capstone into a clear, honest pitch and a demo narrative that proves value — the final step before build mode.

- **Difficulty:** intermediate
- **Estimated time:** 50 min
- **Labs lesson id:** `ais-pitching-and-demo-story`

---

## Cool Feature or Strong Pitch?

Read these out loud. Which sound like a pitch, and which sound like a feature list?

- "Our app uses AI, voice, and images." → *feature list*
- "Our app helps Geniuses understand worksheets faster by combining vision and spoken support." → *pitch*
- "It does a lot of things with AI." → *feature list*
- "It solves one clear problem for one clear user using one strong AI workflow." → *pitch*

> A strong pitch is not hype. It is clarity.

## What a Strong Pitch Includes

Problem · user · solution · AI behavior · product value · trust or responsibility awareness · why it matters.

A strong AI pitch answers:

1. Who is the product for?
2. What problem does it solve?
3. Why is AI the right tool here?
4. What does the system do?
5. Why should someone care?

## Pitch vs Demo Story

- **Pitch** — the product story: problem, value, why it matters
- **Demo story** — the product walkthrough: what the user does, what the AI does, what output they get, why that output is useful

A strong demo story answers: What does the user do first? What input do they provide? What happens next? What does the AI return? What is the result for the user?

Common pitch mistakes: too many features, no clear user, no clear problem, vague AI language, no trust awareness, too much jargon. Common demo mistakes: clicking around without a story, no explanation of what the AI is doing, showing polish without value, hiding limitations instead of naming them.

**Pitching AI responsibly:** do not overclaim, do not pretend the AI is perfect, explain where human review still matters. Naming an honest limitation makes your pitch *more* credible, not weaker.

## Code-Along: Pitch Builder

```python
# pitch_builder.py
# Organize a capstone pitch and demo story.

print("Welcome to the Capstone Pitch Builder\n")

project_name = input("Project name: ")
user = input("Who is the product for? ")
problem = input("What problem does it solve? ")
ai_behavior = input("What does the AI system do? ")
value = input("Why is this useful or important? ")
demo_step_1 = input("What happens first in the demo? ")
demo_step_2 = input("What happens next? ")
demo_result = input("What useful result does the user get? ")

print("\n--- Pitch Summary ---")
print(f"Project Name: {project_name}")
print(f"User: {user}")
print(f"Problem: {problem}")
print(f"AI Behavior: {ai_behavior}")
print(f"Value: {value}")

print("\n--- Demo Story Summary ---")
print(f"Step 1: {demo_step_1}")
print(f"Step 2: {demo_step_2}")
print(f"Result: {demo_result}")

print("\n--- Reflection ---")
print("What should a listener understand in the first 20 seconds?")
print("What part of the demo proves the value most clearly?")
print("What limitation should still be mentioned honestly?")
```

### Sample PITCH.md (excerpt)

```markdown
# Pitch: StudyLens AI

## One-Sentence Pitch
StudyLens AI is a multimodal academic support tool that helps Geniuses
understand worksheets and diagrams through image-aware reasoning and
spoken guidance.

## Problem
Students often struggle to understand visual academic materials quickly.

## Why AI
The product needs to interpret visual content, reason about what matters,
and return support that feels interactive and accessible.

## Trust Note
The system is designed as a support tool, not a final academic authority.
Users should still review important answers and unclear visuals.
```

### Sample DEMO_STORY.md (excerpt)

```markdown
# Demo Story: StudyLens AI

## User Story
A Genius is studying and gets stuck on a worksheet with a diagram
they do not fully understand.

## Demo Flow
1. The Genius uploads or describes the worksheet or diagram.
2. The system analyzes the visual content.
3. The agent returns key findings, a simple explanation, and one next step.
4. The system can also speak the explanation out loud.

## What the Demo Proves
- The product solves a real academic support problem
- Vision and reasoning improve understanding

## Honest Limitation
The system may still misunderstand low-quality or unclear visuals.
```

## Your Turn: Complete Your Launch Package

Write `PITCH.md` and `DEMO_STORY.md` for your capstone covering: project name, user, problem, AI behavior, product value, why AI is used, one trust note, the demo flow, what the demo proves, and one honest limitation.

Then practice: if you only had **30 seconds**, how would you explain what your product does and why it matters? Try writing a 20-second and a 60-second version.

## Week 5 Wrap-Up: The Full Launch Package

Heading into the capstone build phase, you should now have:

- A capstone product vision + tech principles
- `README.md` + `TECHNICAL_DOC.md`
- `DATA_POLICY.md` + `AI_POLICY.md` or `TRUST_AND_SAFETY.md`
- `PROTOTYPE_PLAN.md` + `CAPSTONE_BUILD_PLAN.md`
- `PITCH.md` + `DEMO_STORY.md`

You are not just ready to build. You are ready to explain, defend, and present your capstone like a real AI software venture.
