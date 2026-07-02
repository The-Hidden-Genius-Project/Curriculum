# Deep Dive into Classification: Features and Categories

**Section:** Spring Foundations

Explore how classification algorithms use features to tell categories apart — and what happens when features overlap.

- **Difficulty:** beginner
- **Estimated time:** 35 min
- **Labs lesson id:** `ais-classification-deep-dive`

---

## What Makes Categories Different?

You've built a classifier from rules and learned how labeled data trains models. Now let's dig into the raw material classifiers actually use: **features**.

A **feature** is an attribute of the data that helps differentiate one category from another.

- For a hospital triage system, features might be *age* and *symptoms*
- For a restaurant recommendation system, features might be *order preferences* and *dietary needs*
- For an email spam filter, features might be *specific words*, *sender*, and *punctuation patterns*

Classification algorithms look at features and decide which category an input most likely belongs to.

## Role-Play Classification (The Big Idea)

The classroom version of this lesson turns students into data points. Each person receives a scenario card — "Patient with Flu," "Customer ordering Vegan Meal" — with feature tags attached. Then the group classifies *itself*: everyone with matching symptoms clusters together, everyone with similar preferences forms a group.

Then it gets interesting: the facilitator adds **overlapping features**. A patient has flu symptoms *and* an injury. A customer is vegan *and* gluten-free. Suddenly people belong in two groups at once, and the class has to re-classify.

You can simulate this yourself. Take ten movies you know and classify them by genre. Easy — until you hit the sci-fi comedy or the romantic horror film. Which category wins? What new feature would you need to decide?

## What Overlap Teaches Us

- Real-world data rarely fits categories cleanly
- **Feature selection** — choosing *which* attributes to consider — changes classification results
- Adding new information can force re-classification
- **Misclassification has consequences**: a patient sorted into the wrong triage group, a safe email sorted into spam, a person misidentified by a recognition system

## Reflect

Write down insights from your own classification attempt:

- Which features were most useful for telling categories apart?
- Where did classification get hard?
- How could misclassification happen in a real system like this — and who would it affect?

## Key Takeaways

- Classifiers distinguish categories using features
- Choosing good features is a core design decision that affects accuracy
- Overlapping categories and multi-class problems make classification genuinely hard
- These concepts flow directly into how you'll design AI applications later
