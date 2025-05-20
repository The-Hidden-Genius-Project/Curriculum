<img src="https://github.com/Hgp-GeniusLabs/Curriculum/blob/10734f2c827128dde773ea4f266d154d46977866/Org-Wide/Assets/hgp_logo_original.png" width="150"/>

# Lesson Plan: Prompt Engineering—Mastering AI “Spells”

## **Duration:**
2.5 hours (150 minutes)

## **Lesson Overview:**
This lesson introduces geniuses to the concept of prompt engineering and how the quality of instructions can dramatically change AI outputs. Through group activities and Python code with language models, geniuses develop, refine, and compete to craft the best prompts.

## **Objectives:**
- Understand the importance of well-crafted prompts in AI.
- Practice making prompts clearer, more specific, or more creative.
- Use OpenAI’s API (or a local model) in Python to see prompt effects.
- Reflect on what makes a prompt “good” or “bad.”

## **Materials:**
- Computers with Python, internet access, and OpenAI API key (or local transformer model)
- Projector/display for demonstration
- Paper and pens for physical activity

## **Standards:**
- ISTE Standards: Innovative Designer, Creative Communicator
- CSTA Standards: 2-AP-13 (Use libraries), 3A-ML-01 (Explain AI effects)

## **Lesson Activity:**

### 1. **Introduction & Physical Activity: "Prompt Telephone" (Time: 30 minutes)**
   - **Objective:** Explore how instructions and wording affect AI or human understanding.
   - First student receives a prompt/question (e.g., “Describe pizza”). They whisper a version of it to the next student, who refines or alters wording for clarity. Continue around the group.
   - At the end, compare the final prompt to the original: Which version produces the clearest or most informative AI output?
   - Discussion: How did specificity, detail, and wording shape the result?

### 2. **Code Along (60 min): ChatGPT Playground in Python**
   - **Objective:** Try prompts in real code with OpenAI (or a local model), and observe outputs.
   - Walk through this example:
     ```python
     import openai
     openai.api_key = "YOUR_API_KEY"

     prompt = input("Write your best pizza prompt: ")
     response = openai.Completion.create(
         engine="text-davinci-003",
         prompt=prompt,
         max_tokens=60,
         temperature=0.8
     )
     print(response.choices[0].text)
     ```
   - Experiment: Test specific, vague, silly, or very detailed prompts. Compare and discuss outputs.

### 3. **Guided Practice & Mini Project (45 min): Prompt Battle**
   - **Objective:** Compete to make the model give the best, funniest, or scariest response through prompt design.
   - Each genius invents a creative prompt for "the funniest joke," "the scariest bedtime story," etc.
   - Submit and run the prompts. As a class, vote on which outputs are the best (or weirdest).

### 4. **Share & Reflect (15 min):**
   - **Objective:** Synthesize lessons about prompt quality.
   - What traits made some prompts better? What happened when prompts were vague or confusing?
   - Try a “bad” prompt, compare results, and discuss how little tweaks can make a huge difference.

## **Assessment:**
- Participation in the prompt telephone activity
- Running code with multiple prompts and comparing results
- Submission of a creative prompt for the mini project
- Reflection and class discussion about prompt design

## **Extra Activities:**
- Create a “prompt improvement” chain, where each student revises a prompt one step at a time for clarity.
- Research: What are some jobs or fields using prompt engineering today?
- Try using different parameters (temperature, max_tokens) and see how outputs change.

## **Reflection / Takeaways:**
- What worked well: Geniuses saw how even a few words can shift model output; prompt battle created fun and engagement.
- Improvements: Encourage more experimentation with weird or “edge case” prompts; prepare quick start instructions for API setup.
- Next time: Explore using multi-step or instructive prompts for even more control.
