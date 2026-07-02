# Agents That Talk and Create: TTS and Image Generation

**Section:** Summer Week 4: Agentic AI

Add text-to-speech output to your agent, then give it the ability to generate images as part of solving a task.

- **Difficulty:** intermediate
- **Estimated time:** 70 min
- **Labs lesson id:** `ais-voice-tts-and-image-generating-agents`

---

## Text Only, or Say It Out Loud?

**TTS (text-to-speech)** means the system generates text and then turns that text into audio — a spoken output experience.

When does voice genuinely help?

- A low-vision user wants help understanding a scene → **voice helps**
- A coach wants quick spoken drill reminders during training → **voice helps**
- A user wants step-by-step directions while their hands are busy → **voice helps**
- A designer wants written critique of a flyer draft → *text is enough*
- A user wants a high-stakes health explanation → *extra caution — voice can sound too authoritative*

Voice matters for accessibility, hands-free support, faster feedback, and natural interaction. But here's the trust catch: **spoken output can hide uncertainty**. A weak answer delivered in a polished voice sounds more believable than it deserves. Voice is a product and trust design choice, not just polish.

Responsible voice design: keep spoken output focused and short; communicate uncertainty when needed; avoid sounding like final authority in high-stakes use; use voice where it adds real value.

## Code-Along: Vision + Voice Agent with TTS

```python
# vision_voice_agent.py
# A vision + voice agent workflow with structured text output
# and spoken audio output.

import os
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()
client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

print("Welcome to the Vision + Voice Agent\n")

user_goal = input("What does the user want help with? ")
image_context = input("Describe the image or scene the agent is using: ")

prompt = f"""
You are a vision-aware support agent.

The user's goal is:
"{user_goal}"

The image or scene is described as:
"{image_context}"

Return your answer in this format:

Key Finding:
- ...

Helpful Guidance:
- ...

Next Step:
- ...

Short Spoken Response:
- ...
"""

response = client.responses.create(
    model="gpt-4.1-mini",
    input=prompt
)

text_output = response.output_text
print("\n--- Agent Text Output ---")
print(text_output)

# Create a shorter spoken response from the generated output
spoken_prompt = f"""
Take the following agent output and create a short spoken response
that sounds helpful, clear, and not overly authoritative.

Agent output:
{text_output}

Keep the spoken response under 3 sentences.
"""

spoken_text_response = client.responses.create(
    model="gpt-4.1-mini",
    input=spoken_prompt
)

spoken_text = spoken_text_response.output_text.strip()

print("\n--- Spoken Response Text ---")
print(spoken_text)

# Generate audio and save it
audio_response = client.audio.speech.create(
    model="gpt-4o-mini-tts",
    voice="alloy",
    input=spoken_text
)

with open("agent_response.mp3", "wb") as f:
    f.write(audio_response.read())

print("\nSaved spoken response to agent_response.mp3")
```

Design points baked into this workflow:

- The spoken version is **shorter** than the full text output — short voice output usually beats long speech
- The re-prompt explicitly asks for a tone that is "not overly authoritative"
- Saving the audio file makes the agent feel like real software

## Should the Agent Generate an Image?

Now the third capability: **agents that create visual output**. A strong agent does not generate images just because it can — it generates them **when visuals actually help the user move forward**.

Generate an image when: the user needs a flyer concept, a drill card visual, a story scene, a brand moodboard starter, a study diagram.

Do *not* generate when: text is enough, the user needs factual verification, the output could mislead, or the use case is high-stakes and synthetic visuals could confuse people.

Image generation as an **agent action**:

1. User goal
2. Agent decides whether visual output helps
3. Agent builds a structured prompt (subject, purpose, style, mood, audience, what to avoid)
4. System generates the image
5. **User reviews** and decides what to keep

## Code-Along: Image-Generating Agent

```python
# image_generating_agent.py
# An agent workflow that plans and generates an image for a user task.

import os
import base64
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()
client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

print("Welcome to the Image-Generating Agent\n")

user_goal = input("What does the user want help creating? ")
audience = input("Who is the image for? ")
style = input("What style should the image have? ")
mood = input("What mood should the image have? ")

prompt_builder = f"""
You are an image-planning agent.

The user's goal is:
"{user_goal}"

The audience is:
"{audience}"

The desired style is:
"{style}"

The mood is:
"{mood}"

Write one strong image generation prompt that includes:
- subject
- purpose
- style
- mood
- audience awareness
- useful visual detail

Return only the final image prompt.
"""

prompt_response = client.responses.create(
    model="gpt-4.1-mini",
    input=prompt_builder
)

final_image_prompt = prompt_response.output_text.strip()

print("\n--- Final Image Prompt ---")
print(final_image_prompt)

image_response = client.images.generate(
    model="gpt-image-1",
    prompt=final_image_prompt,
    size="1024x1024"
)

image_base64 = image_response.data[0].b64_json
image_bytes = base64.b64decode(image_base64)

with open("agent_generated_image.png", "wb") as f:
    f.write(image_bytes)

print("\nSaved generated image to agent_generated_image.png")
print("\nTrust Note: This image is AI-generated and should be reviewed before public or professional use.")
```

Key move: the agent **plans the prompt first** instead of jumping straight to generation. The image is not the whole system — the agent still needs the goal, reasoning, prompt planning, trust language, and revision support around it.

## Risks in Generated Visuals

Deceptive visuals · weak representation · stereotypes · generic outputs · mismatch with user need · users assuming the image is factual. Responsible image-generating agents explain that output is synthetic, keep prompts intentional, review before public use, and use generation to support creativity — not deception.

## Your Turn: Add Voice or Image Generation to Your Agent

Create `my_voice_agent.py` and/or `my_image_agent.py`, extending your Week 4 agent concept:

- **Voice:** worksheet explainer with spoken summary, coach agent with drill reminders, accessibility helper with spoken scene guidance
- **Image:** flyer creation agent, training drill card agent, story scene builder, classroom visual explainer

Requirements: agent name, user, user goal, the new output mode (spoken or generated visual), structured prompt or output logic, one trust concern, and one responsible design choice.

## Check Yourself

1. What is TTS, and why can spoken AI feel more believable than text AI?
2. When should an agent generate an image — and when should it not?
3. Why does the agent build the image prompt *before* generating?
