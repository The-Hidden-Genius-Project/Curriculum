# Understanding Machine Learning and Classification

**Section:** Spring Foundations

Discover how AI learns patterns from data and sorts information into categories — and how classification can fail.

- **Difficulty:** beginner
- **Estimated time:** 40 min
- **Labs lesson id:** `ais-machine-learning-and-classification`

---

## Can AI Guess Your Drawing?

Start with a game: go to [quickdraw.withgoogle.com](https://quickdraw.withgoogle.com) and play 1–2 rounds. As you play, notice:

- How fast the AI guesses
- When it gets confused
- When it gets things wrong

Was the AI learning *you*, or recognizing patterns from millions of past drawings?

> The AI isn't thinking — it's recognizing patterns from examples.

## Two Definitions to Remember

**Machine learning** is when computers learn patterns from data instead of being given exact rules.

**Classification** is when AI sorts things into categories.

```
Machine Learning = Learning patterns from data
Classification   = Sorting into groups
```

Examples you already know:

- Spam vs. Not Spam emails
- Face recognition
- Music or video recommendations

Two big questions to always ask: **Who decides the categories? Who decides the data?**

## Build-A-Classifier Challenge

This is the heart of the lesson. You'll simulate how AI classification works — and fails.

### Step 1: Choose a World
Pick **one** thing to classify: shoes, music, food, movies, social media posts, or animals. Create only **2–3 categories**.

### Step 2: Create the Rules
Write down your categories and **3–5 rules** your "AI" will use to classify. Rules must be clear and specific.

> The twist: the AI cannot ask questions — it must decide using only the rules.

### Step 3: Test the AI
Now stress-test your classifier with **edge cases** — examples that don't fit neatly. A sandal-sneaker hybrid. A song that's both rap and rock. If your rules can't decide, your model is *confused*. Real AI teams face exactly this: they either defend their rules or revise them.

## What This Reveals About Real AI

```
Bad data      → Bad AI
Unclear rules → Confused AI
Biased rules  → Biased results
```

AI is human-designed, not neutral. The categories, the rules, and the data all come from people — which means human blind spots become AI blind spots.

## Reflect

Complete these sentences:

- "One thing that made classification difficult was..."
- "AI can make mistakes when..."
- "This activity showed me that AI depends on..."

## Key Takeaways

- Machine learning finds patterns in data rather than following hand-written rules
- Classification is a foundational machine learning task
- Ambiguity, edge cases, and bias are built-in challenges of classification systems
- Next: supervised learning and why *labeled* data matters

## Knowledge check

1. What is machine learning?
   - [ ] Writing exact rules for every situation
   - [x] Computers learning patterns from data instead of being given exact rules
   - [ ] A robot that thinks like a human
   - [ ] Memorizing every possible answer
   > Machine learning is when computers learn patterns from data instead of following only hand-written rules.

2. Which of these is a classification task?
   - [x] Sorting emails into spam and not spam
   - [ ] Adding two numbers together
   - [ ] Displaying a web page
   - [ ] Saving a file to disk
   > Classification means sorting inputs into categories — spam vs. not spam is a classic example.

3. What happens when a classifier is built with biased rules or biased data?
   - [ ] Nothing — AI is always neutral
   - [ ] The AI runs faster
   - [x] The AI produces biased results
   - [ ] The AI refuses to run
   > Bad data leads to bad AI, and biased rules lead to biased results. AI is human-designed, not neutral.

4. Why do edge cases matter when testing a classifier?
   - [ ] They make the test finish faster
   - [x] They reveal where the rules break down or get confused
   - [ ] They are the easiest examples to classify
   - [ ] They are not important
   > Edge cases are examples that do not fit neatly into categories — they expose the limits and ambiguity of a classification system.

