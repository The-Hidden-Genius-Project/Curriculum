# Trust Policies, MVP Scope, and Build Roadmaps

**Section:** Summer Week 5: Capstone Launch

Write data and AI trust policies for your capstone, then define your MVP and a realistic build roadmap.

- **Difficulty:** intermediate
- **Estimated time:** 70 min
- **Labs lesson id:** `ais-trust-policies-and-prototype-planning`

---

## Should the AI Be Allowed to Do That?

Trust has to be **designed**, not bolted on. Sort these:

- A study support agent summarizes homework notes → *allowed*
- A voice agent gives final health advice with no disclaimer → *needs guardrails*
- An image generator creates promotional visuals and clearly labels them AI-generated → *allowed*
- A student support agent stores personal conversations forever without explanation → *needs guardrails*
- A multimodal agent says it is "definitely correct" about a blurry image → *needs guardrails*

If your AI system can use data, speak confidently, inspect images, or generate content — it needs policies.

## The Two Policy Documents

**Data policy** explains: what data the product uses · where it comes from · what is stored or not stored · what needs consent · what should be handled carefully.

**AI / trust policy** explains: what the system should do · what it should not do · when users should review outputs · where caution is needed · what risks are acknowledged.

Strong policy language is clear, honest, specific, realistic, and connected to the actual product. Weak policy language is vague, performative, generic "safe AI" talk.

### Sample DATA_POLICY.md (excerpt)

```markdown
# Data Policy: StudyLens AI

## Data Used
- User-entered text prompts
- Image uploads such as worksheets, diagrams, or classroom handouts

## Data That Requires Extra Care
- Personal student work
- Images that may include names or identifying information

## Data Limits
- The system should avoid collecting unnecessary personal information
- The product should not pretend that uploaded data is private unless
  that privacy is actually guaranteed in the real implementation
```

### Sample AI_POLICY.md (excerpt)

```markdown
# AI Policy: StudyLens AI

## What the AI Helps With
- Explaining worksheets and diagrams
- Suggesting next steps for studying

## What the AI Should Not Pretend to Do
- Guarantee full correctness on every worksheet
- Replace teacher instruction

## Review Required
Users should still review important academic answers and any
explanation that seems uncertain.

## Trust Boundary
The AI should be presented as a support tool, not a final academic authority.
```

Your capstone's trust boundaries, in four lines: what the product helps with · what the product does not decide · what the user should still review · what the AI should never claim.

## From Policies to Build Planning: What Do You Build First?

**MVP** means *minimum viable product* — the smallest version of the product that still proves the value clearly. It should solve the core problem, show the main AI behavior, and be understandable in a demo.

Sort features honestly:

- **Core features** — must exist for the product to make sense (the core image upload, the basic AI output, the main results screen, one clean demo-ready user flow)
- **Stretch features** — would improve it but aren't required (five voice personalities, analytics dashboards)
- **Extras** — distract or waste time (full login system with profiles, social sharing — for a capstone prototype)

> A strong prototype is not the version with the most features. It is the version that proves the idea clearly.

Common build mistakes: too many features, unclear first milestone, no clear MVP, polishing visuals before the workflow works, building everything equally at once.

## Code-Along: Prototype Planner

```python
# prototype_planner.py
# Define MVP scope and capstone build priorities.

print("Welcome to the Prototype Planner\n")

project_name = input("Project name: ")
core_goal = input("What is the main user goal? ")
ai_behavior = input("What is the core AI system behavior? ")
core_features = input("List 2 to 3 core features: ")
stretch_features = input("List 1 to 3 stretch features: ")
first_build = input("What should be built first? ")
success_week6 = input("What should be working by the end of Week 6? ")
success_week7 = input("What should be ready by the end of Week 7? ")

print("\n--- Prototype Planning Summary ---")
print(f"Project Name: {project_name}")
print(f"Core User Goal: {core_goal}")
print(f"Core AI Behavior: {ai_behavior}")
print(f"Core Features: {core_features}")
print(f"Stretch Features: {stretch_features}")
print(f"Build First: {first_build}")
print(f"Week 6 Success: {success_week6}")
print(f"Week 7 Success: {success_week7}")
```

### Sample build plan structure

```markdown
# Capstone Build Plan

## Build First
The main end-to-end user flow: input → AI behavior → structured output

## Week 6 Goal
- Core workflow runs
- AI output is usable
- Product is testable

## Week 7 Goal
- Prototype polished enough to demo
- Docs and trust policy match the final prototype
- Ready to pitch clearly

## Build Priority Order
1. Core user flow
2. Useful AI output
3. Output formatting
4. Voice or extra multimodal feature
5. Polish and pitch prep
```

## Your Turn

1. Write `DATA_POLICY.md` and either `AI_POLICY.md` or `TRUST_AND_SAFETY.md` for your capstone: data use, data limits, trust boundary, user review needs, system limitations, responsible design notes.
2. Write `PROTOTYPE_PLAN.md` (product goal, core user flow, core features, stretch features, in scope, out of scope) and `CAPSTONE_BUILD_PLAN.md` (build-first priority, weekly success goals, biggest risks, build order).

Narrowing scope is a sign of maturity, not weakness — protect your core user flow from feature creep.

## Check Yourself

1. What is one thing an AI policy should explain clearly?
2. What is an MVP, and what should a capstone prototype prove first?
3. What is one difference between a core feature and a stretch feature?
