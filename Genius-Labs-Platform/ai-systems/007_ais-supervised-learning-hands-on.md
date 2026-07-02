# Hands-On with Supervised Learning: Training and Prediction

**Section:** Spring Foundations

Simulate how AI models train on data and make predictions — and meet overfitting for the first time.

- **Difficulty:** beginner
- **Estimated time:** 35 min
- **Labs lesson id:** `ais-supervised-learning-hands-on`

---

## From Learning to Predicting

An AI model's whole purpose is to make **predictions** on data it hasn't seen before. This lesson simulates the full supervised learning loop — training, then testing — using nothing but a deck of playing cards.

## Predict the Card

Here's the game (grab a deck of cards, or play along mentally):

### Training Phase
1. Deal out a sequence of cards that follows some hidden pattern — for example: red, red, black, red, red, black... or ascending numbers, or alternating suits.
2. Study the sequence. This is your **training data**.
3. Write down the patterns you notice (suit order, number sequences, colors).

### Testing Phase
4. Now new cards are revealed one at a time — the **test data**.
5. Before each reveal, **predict** what comes next based on the patterns you learned.
6. Record your predictions and compare with the actual outcomes. How accurate was your "model"?

This is exactly what a supervised learning model does: absorb patterns from training examples, then apply those patterns to predict new cases.

## Overfitting and Underfitting

Two classic failure modes show up in this game — and in every real AI system:

- **Overfitting** — your "model" memorizes the exact training sequence instead of the general pattern. You predicted "7 of hearts" because you saw a 7 of hearts third-from-last in training. When the test data differs even slightly, memorization fails.
- **Underfitting** — your model learned a pattern too simple to be useful ("cards exist"). It can't predict anything meaningful.

The fix for both is the same idea: **diverse, representative training data** and patterns that *generalize*.

## Why Data Diversity Matters

If your training deck only contained hearts, could you predict spades? If a face recognition model only trains on some kinds of faces, whose faces will it fail on? A model can only learn from what it has seen — so what the training data leaves out becomes the model's blind spot.

## Push It Further

Try intentionally altering the pattern midway through the test data. Watch how your prediction accuracy crashes. Real AI systems face this too — it's called *distribution shift*, when the world changes after training.

## Reflect

- What strategy did you use to find patterns, and how well did it work?
- What could you do differently to improve accuracy?
- Where could an overfit model cause real harm?

## Key Takeaways

- Supervised learning = train on labeled examples, then predict on new data
- Overfitting memorizes; good models generalize
- Diverse training data makes models more robust
- Next: time to start writing Python — the language of AI development
