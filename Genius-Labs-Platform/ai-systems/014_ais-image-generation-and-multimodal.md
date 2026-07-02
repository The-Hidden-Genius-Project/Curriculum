# Image Generation and Multimodal AI Systems

**Section:** Summer Week 2: Generative AI Systems

Design structured prompt-to-image workflows, then explore systems that combine text, images, and video concepts.

- **Difficulty:** intermediate
- **Estimated time:** 65 min
- **Labs lesson id:** `ais-image-generation-and-multimodal`

---

## From Words to Visuals

Text generation creates language. **Image generation systems** create new visual content — illustrations, concept art, posters, product mockups, branding images, story visuals — from prompts and learned visual patterns. Both depend on system instructions, structure, and design choices.

## Anatomy of a Strong Image Prompt

Take a weak prompt like "A dog" or "A flyer." What's missing? The core ingredients:

- **Subject** — what is the main thing in the image?
- **Style** — illustration, photo-real, comic, cinematic?
- **Setting** — where is this happening?
- **Mood** — energetic, calm, dramatic?
- **Color palette / composition / perspective**
- **Output purpose** — what is this image *for*?

The prompt-to-image workflow: user goal → prompt design → generation → review → refine → final output selection. Image generation almost always needs **iteration**.

## Code-Along: Image Prompt Lab

```python
# image_prompt_lab.py
# Build structured prompts for image generation systems.

print("Welcome to the Image Prompt Lab\n")

# Collect structured image prompt details
image_goal = input("What is the purpose of the image? ")
subject = input("What is the main subject? ")
style = input("What style should it have? ")
setting = input("What is the setting or environment? ")
mood = input("What mood should the image have? ")

# Build a structured prompt
final_prompt = f"""
Create an image for this purpose: {image_goal}.
Main subject: {subject}.
Style: {style}.
Setting: {setting}.
Mood: {mood}.
The image should be clear, visually strong, and suitable for its intended purpose.
"""

print("\n--- Structured Image Prompt ---")
print(final_prompt)

print("\n--- Reflection ---")
print("What part of the prompt makes the image specific?")
print("What would you refine if the output looked too generic?")
print("What trust or review step would matter before using the image publicly?")
```

### Optional Extension: AI-Improved Prompts

Use the API to turn a rough idea into a stronger image prompt:

```python
# optional_prompt_writer.py
import os
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()
client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

raw_idea = input("Enter a rough image idea: ")

prompt = f"""
You are an image prompt designer.

Take this rough image idea:
"{raw_idea}"

Turn it into a stronger image generation prompt.
Include:
- subject
- style
- setting
- mood
- useful visual detail

Return only the final improved prompt.
"""

response = client.responses.create(model="gpt-4.1-mini", input=prompt)

print("\n--- Improved Image Prompt ---")
print(response.output_text)
```

## Risks in Image Generation

Misleading visuals · stereotypes · bias in generated appearance · weak brand consistency · copyright and originality concerns. Responsible image generation means: be clear about the use case, avoid harmful stereotypes, review outputs carefully, never present synthetic visuals deceptively, and think about fairness and representation.

## Multimodal AI: One Mode or Many?

**Multimodal AI systems** work with more than one type of information — text, image, audio, video, structured data. Common workflows:

- image → caption
- text → image
- text + image → explanation
- image + question → answer
- script → visual concept → video planning

Why it matters: more human-like workflows, stronger creative tools, richer product experiences, better support for design, education, accessibility, and media. Real product ideas: study tools that explain diagrams, AI design assistants, document understanding tools, storyboard builders.

### Video Generation Concepts

Video generation is a modern extension of generative AI — creating scenes, motion-based visuals, short clips. It's harder than still images because **time matters**: consistency across frames, motion, and coherence all have to hold up.

### Multimodal Risks

Synthetic misinformation, deceptive visuals, fake scenes, visual bias, overtrusting generated media. Responsible multimodal design: be clear when outputs are synthetic, review visuals before real-world use, avoid misleading representations, design for transparency.

## Code-Along: Multimodal Workflow Planner

```python
# multimodal_workflow_planner.py
# Design a multimodal AI workflow.

print("Welcome to the Multimodal Workflow Planner\n")

app_name = input("What is the name of your multimodal AI app? ")
input_modes = input("What input modes does it use? (example: text and image) ")
output_mode = input("What output does it create? ")
use_case = input("What real problem or task does it help with? ")
trust_concern = input("What is one trust or ethics concern? ")

print("\n--- Multimodal Workflow Summary ---")
print(f"App Name: {app_name}")
print(f"Input Modes: {input_modes}")
print(f"Output Mode: {output_mode}")
print(f"Use Case: {use_case}")
print(f"Trust Concern: {trust_concern}")

print("\n--- Reflection ---")
print("What makes this app multimodal?")
print("Why are these mixed inputs useful together?")
print("What must be reviewed before using the output seriously?")
```

## Your Turn: Design a Visual or Multimodal System

Create `my_image_generator_system.py` or `my_multimodal_system.py` — a concept for either:

- a **visual AI system** (poster generator, brand concept art assistant, story scene generator...) with a structured prompt workflow, or
- a **multimodal system** using at least two input modes (diagram explainer, storyboard generator, text-plus-image branding assistant...)

Either way, include: system name, input(s), output, one real use case, one trust or ethics concern, and one responsible design choice. Make sure each input mode actually serves a purpose — mixed inputs should strengthen the system, not decorate it.

## Check Yourself

1. What are three things a strong image prompt should include?
2. What is a multimodal AI system?
3. Why is video generation conceptually harder than still-image generation?
