<img src="https://github.com/Hgp-GeniusLabs/Curriculum/blob/10734f2c827128dde773ea4f266d154d46977866/Org-Wide/Assets/hgp_logo_original.png" width="150"/>

# Lesson Plan: Advanced Text Generation: Prompt Engineering

## **Duration:**
2.5 hours (150 minutes)

## **Lesson Overview:**
This lesson introduces geniuses to prompt engineering and advanced uses of large language models. Geniuses will explore how instructions shape AI output through a physical exercise, learn to use the OpenAI API to generate text, and experiment with creative prompting to maximize and critique AI responses.

## **Objectives:**
- Understand the importance of prompt engineering and instruction tuning.
- Use the OpenAI API in Python for advanced text generation.
- Analyze how prompt specificity and ambiguity impact AI outputs.
- Practice crafting, testing, and critiquing prompts.

## **Materials:**
- Computers with Python, VSCode, and internet access
- OpenAI Account & API Key
- openai Python library (`pip install openai`)
- Projector/screen for sharing results

## **Standards:**
- ISTE Standards: Computational Thinker, Creative Communicator  
- CSTA Standards: 2-AP-13 (Use and adapt libraries), 3A-ML-02 (Describe supervised learning and limitations)

## **Lesson Activity:**

### 1. **Introduction & Physical Activity: "Telephone with Prompts" (Time: 30 minutes)**
   - **Objective:** Examine how instruction clarity affects results and translation of instructions through multiple people.
   - Each genius writes instructions for a small task (e.g., draw a star, describe a cake, invent a superhero).
   - Pass instructions to another genius, who executes them. That result is then passed to a third, who interprets it further, and so on.
   - Discuss how each step changed or preserved the original intent. What happened with ambiguous or unclear prompts?

### 2. **Code Along: Using OpenAI API for Text Generation (Time: 60 minutes)**
   - **Objective:** Use Python and OpenAI API to generate text based on prompts.
   - Walk geniuses through getting an API key and installing openai.
   - **Sample code:**
     ```python
     import openai
     openai.api_key = "your-api-key-here"

     prompt = "Write a funny story about a robot who learns to cook."
     response = openai.Completion.create(
         engine="text-davinci-003",
         prompt=prompt,
         max_tokens=80
     )
     print(response.choices[0].text.strip())
     ```
   - Experiment: Change the prompt, add specifics, shift tone or genre, increase/decrease length, etc.

### 3. **Guided Practice & Mini Project: "Prompt Challenge" (Time: 45 minutes)**
   - **Objective:** Encourage creativity and critical testing of prompt effectiveness.
   - Each genius invents a creative or challenging prompt for the AI, runs it, and saves the best outputs.
   - Try making prompts for different genres, tasks, or levels of specificity.
   - Print or save the responses for a classroom gallery.

### 4. **Discussion & Q&A (Time: 15 minutes)**
   - **Objective:** Synthesize learning about prompt engineering.
   - What makes a prompt "good"? When did the AI answer poorly or in unexpected ways?
   - Try purposely vague or “bad” prompts to see unhelpful outputs, and refine them for clarity.

## **Assessment:**
- Participation in the telephone prompts activity and discussion.
- Successful API calls with creative prompt use.
- Submission and sharing of at least one strong AI response.
- Critical thinking demonstrated through exploratory discussion.

## **Extra Activities:**
- Build a small prompt-tuning “game” where geniuses compete for the funniest or most accurate AI output.
- Attempt multi-step tasks (“write and then summarize”, “describe then illustrate” with text).
- Research: How are professional prompt engineers using these skills in industry?

## **Reflection / Takeaways:**
- What worked well: Geniuses clearly saw how instructions change results; prompt experimentation was engaging.
- Improvements: Allow for advance setup (OpenAI accounts) to avoid delays.
- Next time: Explore API parameters (temperature, top_p) for more control, or try a multi-modal model for image/text.
