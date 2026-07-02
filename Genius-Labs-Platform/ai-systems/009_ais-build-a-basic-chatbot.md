# Building a Basic AI Chatbot in Python

**Section:** Spring Foundations

Apply everything from the Spring unit to design, code, and debug your own rule-based chatbot.

- **Difficulty:** intermediate
- **Estimated time:** 60 min
- **Labs lesson id:** `ais-build-a-basic-chatbot`

---

## The Capstone of the Spring Unit

Everything converges here: classification (matching user input to a category of response), prompt thinking (what the user says shapes what comes back), and Python fundamentals. You'll build a working chatbot.

## Chatbot Anatomy

Every basic chatbot has three components:

1. **Greeting** — the bot introduces itself
2. **User input handling** — read what the user types
3. **Response logic** — conditionals and string matching decide what to say back

## Plan Before You Code

Sketch your chatbot on paper or in a doc first:

- What is your bot's personality or purpose?
- What 5–8 kinds of user input will it recognize?
- What will it say when it *doesn't* understand? (Every classifier needs a fallback category!)

## Option 1: Rule-Based Chatbot (Pure Python)

This version uses only the skills from the last lesson — keyword matching and conditionals:

```python
def chatbot_response(user_input):
    # Convert user input to lowercase for case insensitivity
    user_input = user_input.lower()

    # Keyword-based responses
    if "my name is" in user_input:
        name = user_input.split("my name is")[-1].strip()
        return f"Hello {name}, how can I help you today?"

    elif any(greeting in user_input for greeting in ["hello", "hi", "hey"]):
        return "Hello! How can I assist you?"

    elif "your name" in user_input:
        return "I am a simple chatbot."

    elif "how are you" in user_input:
        return "I'm just a program, but I'm functioning as expected. How about you?"

    elif "sorry" in user_input:
        return "It's okay, no worries!"

    elif "help with" in user_input:
        topic = user_input.split("help with")[-1].strip()
        return f"How can I assist you with {topic}?"

    elif "quit" in user_input:
        return "Goodbye! Have a nice day!"

    else:
        return "I'm not sure how to respond to that."

def chat():
    print("Hello, I am your chatbot. How can I assist you today?")

    while True:
        user_input = input("You: ")
        response = chatbot_response(user_input)
        print(f"Bot: {response}")

        if "Goodbye!" in response:
            break

chat()
```

How it works:

- **Name recognition:** if the input includes "my name is," it extracts the name and greets the user personally
- **Greetings:** it checks for common greeting words and responds in kind
- **Help requests:** it pulls the topic out of "help with ..." and echoes it back
- **Exit condition:** "quit" ends the conversation
- **Fallback:** anything unrecognized gets a default response

## Option 2: Pattern-Matching Chatbot with NLTK

For a more powerful approach, the `nltk` library provides a `Chat` utility built on regular-expression patterns:

```bash
pip install nltk
```

```python
import nltk
from nltk.chat.util import Chat, reflections

# Pairs: patterns (regular expressions) and possible responses
pairs = [
    [r"my name is (.*)", ["Hello %1, how can I help you today?"]],
    [r"hi|hey|hello", ["Hello!", "Hey there!"]],
    [r"what is your name?", ["I am a simple chatbot."]],
    [r"how are you?", ["I'm just a bunch of code, but thanks for asking!"]],
    [r"sorry (.*)", ["It's okay, don't worry about it!"]],
    [r"I need help with (.*)", ["How can I assist you with %1?", "What about %1 is troubling you?"]],
    [r"quit", ["Goodbye! Have a nice day!"]],
    [r"(.*)", ["I'm not sure how to respond to that."]],
]

chatbot = Chat(pairs, reflections)

def chat():
    print("Hello, I am your chatbot. How can I assist you today?")
    while True:
        user_input = input("You: ")
        if user_input.lower() == "quit":
            print("Goodbye! Have a nice day!")
            break
        response = chatbot.respond(user_input)
        print("Bot:", response or "I'm not sure how to respond to that.")

chat()
```

- **Pairs** are keyword/response patterns; `(.*)` captures whatever the user typed so `%1` can reuse it
- **Reflections** automatically flip pronouns ("I am" becomes "you are") for more natural replies

## Personalize, Test, Debug

- Add unique responses that reflect *your* personality or interests
- Apply prompt-engineering thinking: what inputs will real users actually type?
- Test edge cases — misspellings, unexpected phrasing, empty input
- Debugging is part of the build: read error messages carefully, fix one thing at a time, rerun

## Key Takeaways

- A chatbot = greeting + input handling + response logic + fallback
- Conditional logic and string matching are a form of rule-based classification
- Testing and debugging are as important as writing the first draft of the code
- You've completed the Spring foundations — the Summer immersion takes these ideas into real AI systems engineering
