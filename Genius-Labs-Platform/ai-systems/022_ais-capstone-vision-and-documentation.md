# Capstone Vision, Tech Principles, and Documentation

**Section:** Summer Week 5: Capstone Launch

Define your capstone product and the principles that guide it, then write a GitHub-ready README and technical doc.

- **Difficulty:** intermediate
- **Estimated time:** 70 min
- **Labs lesson id:** `ais-capstone-vision-and-documentation`

---

## Cool Build or Real Product?

Week 5 turns everything you've explored — foundations, generation, vision, agents — into a **serious capstone-ready software concept**. First test: is your idea a cool build or a real product?

- A chatbot that answers random questions → *cool build*
- A worksheet explainer agent for Geniuses → *real product*
- An agent that does everything for everyone → *cool build (and a red flag)*
- A training feedback assistant for athletes → *real product*

A strong capstone product has: a clear user · a clear problem · a clear AI system behavior · real value · realistic scope · trust and responsibility thinking.

## Product Vision

Answer these five questions in plain language:

1. What is the product?
2. Who is it for?
3. What does it help them do?
4. Why does it matter?
5. Why is AI useful here?

Watch the difference between feature-only thinking ("it can generate images," "it can talk") and product thinking ("it helps *this user* solve *this problem* using these capabilities").

## Tech Principles

**Tech principles** are the rules and values that guide how the product should be built. They answer: what should this system prioritize? What should it avoid? How should it behave?

Examples:

- Build for real user value
- Keep outputs understandable
- Support human review
- Do not overclaim what the AI knows
- Prioritize accessibility
- Use AI only where it adds meaningful value
- Respect privacy and data boundaries

Principles shape product decisions, keep teams focused, improve trust — and keep the capstone from becoming random or overbuilt. Write at least **4** for your project, and make them practical, not vague slogans.

## Code-Along: Capstone Vision Builder

```python
# capstone_vision_builder.py
# Define a capstone product vision and the principles that guide the build.

print("Welcome to the Capstone Vision Builder\n")

project_name = input("What is the name of your capstone project? ")
user = input("Who is the product for? ")
problem = input("What problem does it solve? ")
ai_behavior = input("What AI system behavior does it use? ")
principle_1 = input("Enter tech principle 1: ")
principle_2 = input("Enter tech principle 2: ")
principle_3 = input("Enter tech principle 3: ")

print("\n--- Capstone Vision Summary ---")
print(f"Project Name: {project_name}")
print(f"User: {user}")
print(f"Problem: {problem}")
print(f"AI System Behavior: {ai_behavior}")

print("\n--- Tech Principles ---")
print(f"1. {principle_1}")
print(f"2. {principle_2}")
print(f"3. {principle_3}")
```

## Documentation: The Front Door of Your Project

If a product cannot be explained clearly, it is not ready to build or pitch. Two key artifacts:

**README** — the front door. Product-facing, quick understanding. Sections: project title · one-sentence summary · problem · user · features · AI system behavior · tech stack · setup instructions · roadmap.

**Technical doc** — system-facing, deeper explanation. Sections: system purpose · inputs · outputs · workflow · AI components · dependencies · limitations · future build priorities.

Common documentation mistakes: too vague, too much jargon, missing setup steps, no product explanation, no trust or limitation note. AI projects need *extra* clarity: what the system does, what AI behavior it uses, what users should and should not trust, and what limitations exist. **Document limitations honestly** — it makes the project more credible, not less.

### Sample README.md

```markdown
# CourtSense AI

CourtSense AI is an AI-powered sports analytics software concept that helps
coaches and athletes review practice footage and turn visual movement into
clearer training insight.

## Problem
Practice footage can be difficult to review quickly and consistently.

## User
Basketball coaches and athletes.

## AI System Behavior
- Computer vision
- Object detection
- Tracking
- Multimodal agent feedback

## Features
- Review practice footage
- Detect movement patterns
- Generate coaching support insights

## Tech Stack
- Python
- OpenAI API
- Computer vision workflow concepts

## Setup
1. Open the project in VS Code
2. Install dependencies
3. Add environment variables if using APIs
4. Run the prototype script

## Roadmap
- Improve prototype workflow
- Add spoken coaching summaries
- Prepare full capstone demo
```

### Sample TECHNICAL_DOC.md (excerpt)

```markdown
# Technical Documentation: CourtSense AI

## Inputs
- Practice footage or training video
- Optional user goal or coaching focus

## Outputs
- Movement summaries
- Structured coaching suggestions

## Workflow
1. User provides video or frame context
2. System identifies relevant visual patterns
3. Agent organizes findings
4. System returns structured insight
5. Human coach reviews output

## Current Limitations
- Prototype is concept-level, not full real-time vision
- Human review is still required for meaningful coaching use

## Next Technical Priorities
- Define MVP workflow
- Build clearer prototype outputs
```

## Your Turn

1. Create `my_capstone_vision.py` printing your project name, user, problem, AI behavior, why it matters, and at least 4 tech principles.
2. Write your own `README.md` and `TECHNICAL_DOC.md` covering: title, one-sentence summary, user, problem, AI behavior, features, tech stack, setup, workflow, limitations, and roadmap.

Test your README with one question: would a new person understand the product from the first paragraph?

## Check Yourself

1. What makes an AI app feel like a real product instead of a feature list?
2. What is one difference between a README and a technical doc?
3. Why should limitations be documented honestly?
