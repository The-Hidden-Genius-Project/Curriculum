# Agentic AI: Agents That See and Reason

**Section:** Summer Week 4: Agentic AI

Learn what separates an agent from a chatbot, and build a vision + reasoning agent workflow with the OpenAI API.

- **Difficulty:** intermediate
- **Estimated time:** 70 min
- **Labs lesson id:** `ais-agents-that-see-and-reason`

---

## Chatbot or Agent?

Which is which?

- A system answers one question with one paragraph → *chatbot*
- A system looks at an image of a worksheet and explains it out loud → *agent*
- A system replies to "hello" with a friendly message → *chatbot*
- A system receives a goal, checks an image, then decides what to say next → *agent*

**An agentic AI system does more than return one answer.** It can:

- receive a **goal**
- inspect **input**
- **reason** through what matters
- **choose** a response or next step
- sometimes use tools or workflows

A chatbot is one request, one response. An agent is a goal, steps, perception, decisions, and outputs connected to a task.

## Multimodal Agents

A **multimodal agent** works with more than one type of input or output — for example: *image in → text reasoning → spoken response out*. Vision + reasoning + voice systems can inspect a scene, answer a question about what they see, give guidance, and speak the response. This creates a more embodied product experience.

Real use cases: worksheet explainer agent, accessibility assistant, training coach, visual design reviewer, event setup helper, scene-aware support tool.

Core parts of a vision-and-voice agent workflow:

1. User goal
2. Image or scene input
3. Agent reasoning step
4. Response decision
5. Spoken or text output
6. Trust or review layer

## The Agent Sees the Image *in Relation to the Goal*

A vision + reasoning agent isn't just describing a picture. The same image supports very different tasks depending on the user's goal:

- explain it · critique it · improve it · find a problem in it · summarize it · warn about it

A Genius uploads a worksheet wanting help understanding it → the agent should **explain**. A designer uploads a flyer draft wanting critique → the agent should **analyze and advise**. Goal-awareness is what makes it an agent.

## Risks in Agents That See and Talk

Overconfidence · weak scene understanding · misleading spoken tone · users trusting the system too quickly · privacy concerns with image input · poor decisions from incomplete context.

Responsible design: do not pretend certainty; make the task clear; be careful with high-stakes uses; communicate when outputs should be reviewed; design for **support, not blind authority**.

## Code-Along: Agent Workflow Planner

```python
# vision_voice_agent_planner.py
# Design a multimodal agent that can see and talk.

print("Welcome to the Vision + Voice Agent Planner\n")

agent_name = input("What is the name of your agent? ")
user_goal = input("What does the user want help with? ")
visual_input = input("What kind of image or scene does the agent inspect? ")
spoken_output = input("What kind of spoken response should the agent give? ")
trust_concern = input("What is one trust or ethics concern? ")

print("\n--- Multimodal Agent Summary ---")
print(f"Agent Name: {agent_name}")
print(f"User Goal: {user_goal}")
print(f"Visual Input: {visual_input}")
print(f"Spoken Output: {spoken_output}")
print(f"Trust Concern: {trust_concern}")
```

The staged workflow an agent follows:

```python
# optional_agent_steps.py
agent_steps = [
    "Step 1: Receive the user's goal",
    "Step 2: Inspect the image or scene",
    "Step 3: Identify the most relevant visual information",
    "Step 4: Decide what guidance to give",
    "Step 5: Return a spoken or text response",
    "Step 6: Add a trust note or review reminder if needed"
]

print("\n--- Example Agent Workflow ---")
for step in agent_steps:
    print(step)
```

## Code-Along: Vision + Reasoning Agent (OpenAI API)

Setup: `pip install openai python-dotenv` and a `.env` with `OPENAI_API_KEY`.

```python
# vision_reasoning_agent.py
# A simple vision + reasoning agent workflow.

import os
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()
client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

print("Welcome to the Vision + Reasoning Agent\n")

user_goal = input("What does the user want help with? ")
image_context = input("Describe the image or visual scene the agent is working from: ")

prompt = f"""
You are a vision-aware support agent.

The user's goal is:
"{user_goal}"

The image or visual scene is described as:
"{image_context}"

Your job is to:
1. Identify the most important visual details for the user's goal
2. Explain what seems most relevant
3. Suggest one useful next step
4. Add one short caution note if the image description may be incomplete or uncertain

Return your answer in this format:

Key Visual Findings:
- ...

Why It Matters:
- ...

Suggested Next Step:
- ...

Caution Note:
- ...
"""

response = client.responses.create(
    model="gpt-4.1-mini",
    input=prompt
)

print("\n--- Vision Agent Output ---")
print(response.output_text)

print("\n--- Reflection ---")
print("Did the output match the user's goal?")
print("What part of the response should still be reviewed by a human?")
```

Notice: the **structured output format** (findings → why it matters → next step → caution) is what makes this feel like software, not a chat. The caution note is a *designed-in* trust feature.

## Your Turn: Build a Vision-Aware Agent

Create `my_vision_agent.py` — a vision-aware agent for a real use case: worksheet explainer, flyer feedback agent, sports form review agent, room setup checker, accessibility scene explainer. Include:

- agent name · user · user goal · image or scene input type
- structured output sections
- one trust or ethics concern
- one responsible design choice

Ask: Why is this an agent and not just a chatbot? Why does it need vision? What should users never trust blindly?

## Check Yourself

1. What makes an AI system agentic?
2. Why is a simple visual description not always enough for an image-aware agent?
3. What is one trust risk in an agent that can see and talk?

## Knowledge check

1. What is the key difference between a chatbot and an agent?
   - [ ] Agents are always voice-enabled
   - [x] A chatbot gives one response; an agent works through a goal with perception, reasoning, and decisions
   - [ ] Chatbots are smarter
   - [ ] There is no difference
   > A chatbot is one request, one response. An agent receives a goal, inspects input, reasons, and chooses next steps connected to a task.

2. What makes an agent multimodal?
   - [ ] It runs on multiple servers
   - [x] It works with more than one type of input or output, like images plus voice
   - [ ] It answers multiple users at once
   - [ ] It uses multiple programming languages
   > Multimodal agents combine modes — for example image in, text reasoning, spoken response out.

3. Why does the user’s goal matter so much in a vision agent?
   - [x] It changes what the agent should notice and do with the same image
   - [ ] It makes the image higher resolution
   - [ ] It is only needed for billing
   - [ ] Goals are not important — describing the image is always enough
   > The same image can require explanation, critique, improvement, or a warning — the goal shapes the whole workflow.

4. Which is a responsible design choice for an agent that speaks its answers?
   - [ ] Make it sound maximally confident at all times
   - [ ] Hide its limitations so users trust it more
   - [x] Communicate uncertainty and remind users when outputs should be reviewed
   - [ ] Never let it decline a task
   > Voice can make weak answers sound convincing, so agents should be designed for support — not blind authority — with visible trust language.

