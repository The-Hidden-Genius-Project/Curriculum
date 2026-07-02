# Introduction to Supervised Learning

**Section:** Spring Foundations

Understand how labeled data guides AI models and why accurate labeling makes or breaks a system.

- **Difficulty:** beginner
- **Estimated time:** 35 min
- **Labs lesson id:** `ais-intro-to-supervised-learning`

---

## From Classification to Supervised Learning

In the last lesson you built a classifier from rules. But most modern AI doesn't get its rules written by hand — it *learns* them from **labeled data**. That's supervised learning.

**Supervised learning** is when an AI model learns from examples that come with the correct answer (the *label*) attached. Show it thousands of images labeled "cat" or "dog," and it learns the patterns that distinguish them.

Real examples:

- **Image recognition** — photos labeled with what they contain
- **Language translation** — sentences paired with their translations

Want to feel it in action? Try the supervised learning mode of **Art Bot** at [art-bot.net/game](https://art-bot.net/game/) — you train the bot by labeling examples.

## Blindfolded Data Labeling (The Big Idea)

The classroom version of this lesson uses a memorable exercise. One partner is the "AI model" — blindfolded. The other is the "Trainer."

1. The Trainer presents items to the AI model, describing each one and stating its label: "This is smooth, round, and fits in your hand — it's a **baseball**."
2. After several labeled examples, the AI model is handed *new* items and must guess what they are based only on prior descriptions.
3. Then roles rotate.

Why the blindfold? Because an untrained model knows *nothing* except what its training data tells it. If the Trainer's descriptions (labels) are vague, wrong, or incomplete, the model's guesses fail. That is exactly how real AI models depend on labeled data.

Even without a partner, you can run this mentally: how would you describe five objects around you so precisely that someone who has never seen them could identify a sixth?

## Training Data vs. Testing Data

- **Training data** — the labeled examples the model learns from
- **Testing data** — new examples used to check whether the model actually learned general patterns (not just memorized)

## What Happens When Labels Go Wrong?

Think of data that could be mislabeled — a tumor scan labeled "healthy," a legitimate email labeled "spam," a face labeled with the wrong name. Mislabeled data doesn't just cause one mistake; it teaches the model the *wrong pattern*, which repeats at scale.

## Reflect

Write a few sentences: how does the blindfolded experience relate to AI learning from data? What difficulties come from having no direct "sight" of the world — only descriptions someone else provides?

## Key Takeaways

- Supervised learning trains models with labeled examples
- The quality of labels directly determines the quality of the model
- Training data teaches; testing data verifies
- Next: prompt engineering — how *your words* shape AI behavior
