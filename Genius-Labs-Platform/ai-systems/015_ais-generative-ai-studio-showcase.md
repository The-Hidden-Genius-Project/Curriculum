# Generative AI Studio: Responsible Creation and Showcase

**Section:** Summer Week 2: Generative AI Systems

Refine your generative AI concept into a purposeful, trustworthy software idea and prepare it for showcase.

- **Difficulty:** intermediate
- **Estimated time:** 45 min
- **Labs lesson id:** `ais-generative-ai-studio-showcase`

---

## Cool Generation or Useful Generation?

Studio day. This week wasn't about generation for generation's sake — it was about understanding **when creative AI becomes a real system that helps someone**. Test your instincts:

- A tool that generates random fantasy creature names → *cool*
- A tool that generates study guides from class topics → *useful*
- A tool that creates flashy abstract wallpapers → *cool*
- A tool that generates flyer concepts for community events → *useful*
- A tool that generates next-step plans for internship prep → *useful*

For each idea, ask: Who would use it? What problem does it solve? Could it become a real software product?

## Strong vs Weak Generative Concepts

**Weak concepts** have: vague purpose, no real user, generation added just because it seems impressive, no responsible design thinking, no structure in the output.

**Strong concepts** have: useful output, product clarity, clear workflow, bounded prompts, review or trust features, and a realistic audience.

Generation is the *right* AI behavior when the product needs new content — drafting, designing, transforming, creating — and rigid categories would not be enough.

## Product Questions Every Builder Should Answer

- What does the system generate?
- Why would a user want that?
- What input does the system need?
- What output format is most useful?
- What should users still double-check?

## Code-Along: Generative System Summary Tool

```python
# generative_system_summary.py
# Summarize a generative AI software concept.

print("Welcome to the Generative System Summary Tool\n")

system_name = input("What is the name of your generative AI system? ")
user = input("Who is the system for? ")
input_type = input("What input does the system take? ")
output_type = input("What does the system generate? ")
use_case = input("What real task or problem does it help with? ")
trust_concern = input("What is one trust or ethics concern? ")
responsible_design = input("What is one responsible design choice? ")

print("\n--- Generative AI Software Summary ---")
print(f"System Name: {system_name}")
print(f"User: {user}")
print(f"Input Type: {input_type}")
print(f"Generated Output: {output_type}")
print(f"Use Case: {use_case}")
print(f"Trust Concern: {trust_concern}")
print(f"Responsible Design Choice: {responsible_design}")

print("\n--- Reflection ---")
print("Why is generation the right AI behavior for this product?")
print("What should the user still review before trusting the output?")
```

### Optional: Polish the Summary with the API

```python
# optional_summary_polisher.py
import os
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()
client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

raw_summary = input("Paste your rough generative AI system summary: ")

prompt = f"""
You are a technical AI systems writing assistant.

Take this rough generative AI software summary:
"{raw_summary}"

Rewrite it so it is:
- clearer
- more structured
- more professional
- still easy for a high school Genius to understand

Return labeled sections for:
1. System Name
2. User
3. Input
4. Output
5. Use Case
6. Trust Concern
7. Responsible Design Choice
"""

response = client.responses.create(model="gpt-4.1-mini", input=prompt)

print("\n--- Polished Summary ---")
print(response.output_text)
```

## Your Turn: Finalize Your Week 2 Showcase Concept

Create `week2_generative_system_showcase.py` — your refined generative AI software concept using text, image, or multimodal generation. It must clearly explain:

- system name · user · input · output · use case
- **why generation is the correct AI behavior** (not classification, not rules)
- one trust or ethics concern
- one responsible design choice

Example from the source curriculum:

```python
system_name = "PosterPulse AI"
user = "Youth organizers and student leaders"
input_type = "Event theme, audience, visual tone, and key message"
output_type = "Poster concept text and structured image prompt"
use_case = "Help users generate stronger promotional visuals for events"
why_generation = "The system needs to create new visual and textual content, not just classify existing information"
trust_concern = "The output could be visually misleading or not match the intended audience well"
responsible_design = "The system should require user review before any public use and should avoid harmful or stereotypical imagery"
```

If presenting, be ready to state your system name, what it generates, who it's for, one trust concern, and one responsible design choice — in under a minute.

## Week 2 Wrap-Up

You should now have: a named generative AI system concept, experience with text generation workflows and image prompt structure, a multimodal idea, at least one OpenAI-powered prototype, and a clearer sense of how generative AI becomes real software. Next week: AI systems that **see**.
