# Introduction to Python for AI Chatbots

**Section:** Spring Foundations

Learn Python basics — variables, input/output, and conditionals — by writing your first conversational script.

- **Difficulty:** beginner
- **Estimated time:** 45 min
- **Labs lesson id:** `ais-python-for-ai-chatbots`

---

## Why Python for AI?

Python is the most popular language in AI development. It's readable, beginner-friendly, and has a massive ecosystem of AI libraries. Every concept you've learned so far — classification, prediction, prompts — gets *built* in code, and Python is where you'll build it.

This lesson covers the Python fundamentals you need for your chatbot project.

## Variables and Data Types

Variables store values. Python figures out the type for you:

```python
name = "Jordan"        # string (text)
age = 16               # integer (whole number)
gpa = 3.8              # float (decimal)
is_genius = True       # boolean (True/False)
```

Here's a small classic program showing variables changing over time (a Fibonacci-style loop):

```python
a, b = 0, 1
while b < 10:
    print(b)
    a, b = b, a + b
```

## Input and Output

A chatbot is fundamentally an input/output loop: read what the user says, respond.

```python
name = input("What is your name? ")
print("Nice to meet you, " + name + "!")
```

- `input()` pauses and waits for the user to type something, returning it as a string
- `print()` displays output

## Conditionals: Making Decisions

Conditionals let your program respond differently based on the input — the beating heart of a rule-based chatbot:

```python
mood = input("How are you feeling today? ")

if mood == "good":
    print("That's great to hear!")
elif mood == "bad":
    print("Sorry to hear that. Hope your day gets better.")
else:
    print("Thanks for sharing!")
```

## Build a Simple Conversational Script

Now combine everything. Write a program that:

1. Asks the user for their name and greets them
2. Asks at least two more questions
3. Responds differently based on the answers

Starter:

```python
# my_first_conversation.py

name = input("Hi! What's your name? ")
print(f"Nice to meet you, {name}!")

hobby = input("What do you like to do for fun? ")

if "game" in hobby.lower():
    print("A gamer! Have you ever thought about building your own game?")
elif "sport" in hobby.lower():
    print("Nice — staying active is a genius move.")
else:
    print(f"{hobby} sounds interesting! Tell me more next time.")

favorite = input("What's your favorite subject? ")
print(f"{favorite} is a great choice. See you around, {name}!")
```

Note the `f"..."` strings — **f-strings** let you drop variables directly into text with curly braces.

## Your Turn: Extend It

- Add at least one more interaction to your program
- Get creative with the responses — give your script personality
- If you're moving fast, experiment with a **list** to store multiple possible replies:

```python
replies = ["Interesting!", "Tell me more.", "That's cool."]
print(replies[0])
```

## Key Takeaways

- Variables, input/output, and conditionals are the core building blocks
- A conversational program is a loop of input → decision → output
- These exact skills power the chatbot you build next lesson
