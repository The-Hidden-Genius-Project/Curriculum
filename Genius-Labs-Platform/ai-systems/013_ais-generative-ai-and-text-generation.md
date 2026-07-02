# Generative AI and Text Generation Systems

**Section:** Summer Week 2: Generative AI Systems

Move from systems that identify to systems that create — build OpenAI-powered text generators and learn why prompt design is system design.

- **Difficulty:** intermediate
- **Estimated time:** 70 min
- **Labs lesson id:** `ais-generative-ai-and-text-generation`

---

## Classify It or Generate It?

Week 1 was about systems that identify, sort, and rank. This week begins with systems that **create**.

Which of these is classification, and which is generation?

- Label an email as spam or not spam → *classification*
- Write a short thank-you email → *generation*
- Identify whether an image contains a dog → *classification*
- Create three slogan ideas for a business → *generation*

**Generative AI systems create new outputs** — text, images, music, code, video, ideas, structured content — based on patterns learned from data. Classification chooses from existing categories; generation creates what could come next.

## What Makes Generative AI Powerful — and Risky

Powerful: flexibility, speed, creativity support, personalization, content transformation, idea expansion.

Risky: **hallucinations**, false information, biased output, harmful content, overconfidence, synthetic media misuse, unclear originality.

Responsible generative design: make the task clear, constrain the output, communicate limits, avoid pretending certainty, add review for important use cases, and think about who could be affected.

## Prompting Is System Design

> Prompts are not magic words. Prompts are system instructions.

A strong prompt defines: **role, task, audience, format, tone, and boundaries**. Compare:

- Weak: "Help with homework"
- Strong: "Create a 5-point study guide for a biology quiz on cell division using simple language"

- Weak: "Summarize this"
- Strong: "Summarize this article in 3 bullet points and include one key takeaway"

Vague prompts create vague output. Strong prompts define what the system is, what it should do, who the output is for, what format to use, and what boundaries to respect.

## Code-Along: Text Generator Lab

Setup: `pip install openai python-dotenv`, and a `.env` file with your `OPENAI_API_KEY`.

```python
# text_generator_lab.py
# Uses the OpenAI API to generate a short structured response.

import os
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()
client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

print("Welcome to the Text Generator Lab\n")

topic = input("What topic should the system generate on? ")

prompt = f"""
You are a helpful generative AI system.

Generate a short response about this topic:
"{topic}"

Return your answer in this format:
Title: <short title>
Response: <3 to 4 sentence response>
"""

response = client.responses.create(
    model="gpt-4.1-mini",
    input=prompt
)

print("\n--- Generated Output ---")
print(response.output_text)

print("\n--- Reflection ---")
print("What kind of input did this system take?")
print("What kind of output did it create?")
print("How is this different from a classifier?")
```

## Code-Along: Prompt Quality Lab

Now *prove* that prompt design changes output quality — run a weak prompt and a strong prompt side by side:

```python
# prompt_quality_lab.py
# Compares weak prompting and strong prompting in a text generation system.

import os
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()
client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

print("Welcome to the Prompt Quality Lab\n")

topic = input("Enter a topic for text generation: ")

# Weak prompt
weak_prompt = f"""
Write something about {topic}.
"""

# Strong prompt
strong_prompt = f"""
You are a helpful writing assistant.

Create a short response about this topic:
"{topic}"

Requirements:
- Write for high school Geniuses
- Use clear and engaging language
- Include a short title
- Include 3 bullet points
- End with 1 encouraging takeaway sentence
"""

weak_response = client.responses.create(model="gpt-4.1-mini", input=weak_prompt)
strong_response = client.responses.create(model="gpt-4.1-mini", input=strong_prompt)

print("\n--- Weak Prompt Output ---")
print(weak_response.output_text)

print("\n--- Strong Prompt Output ---")
print(strong_response.output_text)

print("\n--- Reflection ---")
print("Which output was clearer?")
print("Which one was easier to use in a real product?")
print("What did the stronger prompt add?")
```

Comparing outputs like this is a real engineering habit — a writing tool in production would use **prompt templates**, not fully open-ended prompting.

## Common Text Generation Tasks

Summarization · rewriting · brainstorming · explanations · outlines · captions · structured responses · first drafts. Real products: study guide tools, AI writing assistants, customer support draft tools, note summarizers.

## Your Turn: Build a Text Generation Tool

Create `my_text_generator.py` — one focused text generation use case (study guide generator, email draft helper, caption generator, action plan generator...). Requirements:

- system name, one input, one text generation task
- structured output (title, numbered points, next step — pick a format)
- one strong prompt design choice you made deliberately
- one trust or review note printed with the output

Example trust note: *"These ideas can help start the thinking process, but a user should still choose what is strongest and most realistic."*

## Check Yourself

1. What is generative AI, and how is generation different from classification?
2. What makes a prompt strong?
3. Why might a generated text output still need human review?

## Knowledge check

1. What does a generative AI system do?
   - [ ] Decides which existing category an input belongs to
   - [x] Creates new outputs like text or images based on learned patterns
   - [ ] Only stores and retrieves data
   - [ ] Ranks search results
   > Generation creates new content from patterns; classification decides between existing categories.

2. Which is the strongest prompt?
   - [ ] Write something about leadership.
   - [ ] Say anything.
   - [x] Write a short motivational paragraph about leadership for high school Geniuses preparing for interviews.
   - [ ] Leadership.
   > Strong prompts define role, task, audience, format, and constraints — the third option specifies audience, purpose, and scope.

3. What is a hallucination in generative AI?
   - [x] When the model output is confidently wrong or invented
   - [ ] When the model refuses to answer
   - [ ] When the model runs slowly
   - [ ] When the output is too short
   > Generative models can produce false information stated confidently — a key reason generated content needs review.

4. Why would a real app use prompt templates instead of fully open-ended prompting?
   - [ ] Templates make the AI sentient
   - [x] Templates produce consistent, structured, usable outputs for every user
   - [ ] Templates are required by law
   - [ ] Open-ended prompts cost nothing
   > A vague prompt in an app produces vague results for every user — templates bake in the task, format, and boundaries.

