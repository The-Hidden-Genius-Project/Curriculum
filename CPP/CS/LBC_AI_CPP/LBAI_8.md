<img src="https://github.com/Hgp-GeniusLabs/Curriculum/blob/10734f2c827128dde773ea4f266d154d46977866/Org-Wide/Assets/hgp_logo_original.png" width="150"/>

# Lesson Plan: The Turing Test—Humans vs. Chatbots

## **Duration:**
2.5 hours (150 minutes)

## **Lesson Overview:**
In this lesson, geniuses explore Alan Turing’s question “Can machines think?” by experiencing and conducting their own Turing Test. They compare human vs. AI dialogue, critique chatbot strengths/weaknesses, and test their own ability to both fool and detect bots.

## **Objectives:**
- Understand the concept and history of the Turing Test.
- Critically analyze the output of conversational AI vs. humans.
- Use OpenAI’s ChatCompletion API (or prewritten responses) to interact with chatbots.
- Reflect on what makes answers seem “human” or “robotic.”

## **Materials:**
- Computers with Python, OpenAI API key (or prepared chatbot answers for offline activity)
- Projector/display for demo and class debate
- Paper and pens for Turing Test ballots

## **Standards:**
- ISTE Standards: Computational Thinker, Creative Communicator, Digital Citizen
- CSTA Standards: 1B-AP-09 (Create programs), 2-AI-03 (Discuss strengths/limitations of conversational AI)

## **Lesson Activity:**

### 1. **Introduction & Physical Activity: The Turing Test (Time: 30 minutes)**
   - **Objective:** Experience the core idea of the Turing Test in action.
   - Teacher presents a series of answers to open-ended questions (“What is love?”, “Tell a joke”)—some written by humans, others by bots.
   - Students try to guess which is which, voting anonymously.
   - Prize for the most accurate “bot detector.”
   - Discussion: What clues gave away a bot or a human? Were any surprises?

### 2. **Code Along (60 min): Use an OpenAI Chatbot**
   - **Objective:** Interact with a real AI chatbot, compare to human answers.
   - Walk through this code:
     ```python
     import openai
     openai.api_key = "YOUR_KEY"

     response = openai.ChatCompletion.create(
         model="gpt-3.5-turbo",
         messages=[
             {"role": "system", "content": "You are a helpful assistant."},
             {"role": "user", "content": "What is the meaning of life?"},
         ]
     )
     print(response['choices'][0]['message']['content'])
     ```
   - Try questions like: “Tell me a bad pun.” “What’s your favorite animal?” “What’s something only a human would say?”

### 3. **Guided Practice & Mini Project (45 min): Fool the Panel**
   - **Objective:** Attempt to outsmart classmates and the chatbot.
   - Students write tricky, ambiguous, or funny prompts; collect both student and bot-generated answers.
   - Hold a mini Turing Test with their class: can participants tell which is human and which is AI?
   - Debrief: What questions are hardest for bots to answer “naturally”? What were the best “fools”?

### 4. **Share & Reflect (15 min):**
   - **Objective:** Probe deeper into how we recognize “humanness” in conversation.
   - How convincing was the chatbot? What mistakes or patterns gave it away?
   - What makes a “human” answer? Where do bots still fall short, and what might change in the future?

## **Assessment:**
- Participation in the Turing Test and group discussion.
- Running code and experimenting with different chatbot prompts.
- Sharing and analyzing results of their own Turing Test game.
- Reflections on “humanness” and AI limitations.

## **Extra Activities:**
- Research the history of the Turing Test and other famous chatbot experiments (ELIZA, Eugene Goostman, etc.).
- Try the activity with AI image generation (“Which drawing is real?”)
- Challenge: Try to “train” the class as a human chatbot and see if they can fool a new group.

## **Reflection / Takeaways:**
- What worked well: Geniuses enjoyed the “Turing Test game” and debate about humanness; competition raised engagement.
- Improvements: Collect and prepare better/more ambiguous Q&A samples ahead of time.
- Next time: Explore adversarial QA, “prompt injection,” or multi-turn dialog for deeper tests.
