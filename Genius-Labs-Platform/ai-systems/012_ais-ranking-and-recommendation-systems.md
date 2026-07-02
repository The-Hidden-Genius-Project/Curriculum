# Ranking, Recommendation, and Pattern Systems

**Section:** Summer Week 1: AI Systems Foundations

Learn how AI decides what you see next — build a recommendation ranker and complete your Week 1 AI system brief.

- **Difficulty:** intermediate
- **Estimated time:** 50 min
- **Labs lesson id:** `ais-ranking-and-recommendation-systems`

---

## Some AI Decides What Something Is. Other AI Decides What You See Next.

Many modern AI systems do not just classify. They **score, rank, suggest, sort, prioritize, and recommend**. These pattern systems shape your feed, your playlist, your search results — and your attention.

Three behaviors to distinguish:

- **Classification:** what category is this?
- **Recommendation:** what might this user want next?
- **Ranking:** what should appear first or higher?

Examples: a music app suggesting songs (recommendation), a spam filter labeling a message (classification), a search engine ordering results (ranking).

## What These Systems Use

Recommendation systems draw on: user history, clicks, likes, preferences, similar users, item similarity, timing and context.

Ranking systems draw on: relevance, confidence score, popularity, urgency, match to user needs — and sometimes **business priorities**.

## The Power and the Risk

Pattern systems influence attention, shape decisions, and save time. But they can also create:

- **bias** in what gets shown
- **repetition** and filter bubbles
- pushing what is *profitable* instead of what is *best*
- hidden assumptions and over-personalization

Responsible pattern systems explain why something is suggested, allow user control, include diversity in results, and avoid manipulative ranking.

## Code-Along: Recommendation Ranker

Build a simple recommendation and ranking simulator:

```python
# recommendation_ranker.py
# Simulates a simple recommendation and ranking system.

print("Welcome to the Recommendation Ranker\n")

# Ask the user for interests
interest_1 = input("Enter one interest: ").lower()
interest_2 = input("Enter another interest: ").lower()

# Example items the system could recommend
items = [
    {"name": "Intro to Python Workshop", "tags": ["technology", "coding", "problem solving"]},
    {"name": "Community Leadership Lab", "tags": ["leadership", "community", "service"]},
    {"name": "AI Design Sprint", "tags": ["technology", "design", "innovation"]},
    {"name": "Career Exploration Panel", "tags": ["career", "leadership", "future"]},
    {"name": "Media Arts Studio", "tags": ["design", "creativity", "art"]}
]

# Score items based on matching interests
for item in items:
    score = 0
    if interest_1 in item["tags"]:
        score += 1
    if interest_2 in item["tags"]:
        score += 1
    item["score"] = score

# Rank items from highest score to lowest
ranked_items = sorted(items, key=lambda item: item["score"], reverse=True)

print("\n--- Ranked Recommendations ---")
for item in ranked_items:
    print(f"{item['name']} | Score: {item['score']} | Tags: {', '.join(item['tags'])}")

print("\n--- Reflection ---")
print("This is a simple recommendation system based on matching interests.")
print("Real recommendation systems may use more data, behavior patterns, and user history.")
```

Notice the pattern: **ranking needs scoring logic**, and the same system gives different outputs to different users. Extensions to try: weighted scoring, a "why this was recommended" explanation, or a diversity rule so repeated tag types don't dominate the results.

## Your Turn: Complete Your Week 1 AI System Brief

This wraps up the Week 1 mini-project. Create `week1_ai_system_brief.py` — a complete concept brief for your AI system that includes:

- system name
- input type and output type
- task type
- learning type (supervised, unsupervised, or both)
- system behavior: does it classify, recommend, rank, detect, or generate?
- one major risk
- one responsible design choice
- one short mission statement

Example shape:

```python
# week1_ai_system_brief.py

print("Week 1 AI System Brief\n")

system_name = "PathSuggest AI"
input_type = "Student interests and goals"
output_type = "Ranked learning and career suggestions"
task_type = "Recommendation and ranking"
learning_type = "Could use supervised learning, pattern data, or recommendation logic"
system_behavior = "Suggests and ranks next-step opportunities"
major_risk = "The system could keep recommending narrow options and miss broader possibilities"
responsible_design = "The system should include diverse suggestions and explain why items are recommended"
mission_statement = "Help Geniuses discover meaningful next steps with clearer and more supportive guidance"

print(f"System Name: {system_name}")
print(f"Input Type: {input_type}")
print(f"Output Type: {output_type}")
print(f"Task Type: {task_type}")
print(f"Learning Type: {learning_type}")
print(f"System Behavior: {system_behavior}")
print(f"Major Risk: {major_risk}")
print(f"Responsible Design Choice: {responsible_design}")
print(f"Mission Statement: {mission_statement}")
```

## Week 1 Wrap-Up

By the end of this week you should have: a named AI system concept with defined input and output, a learning setup, a system behavior, at least one identified risk, at least one responsible design choice, and a first OpenAI-powered mini-tool. AI systems can classify, recommend, rank, detect, and generate — strong builders understand both **system behavior** and **system responsibility**.

## Check Yourself

1. What is the difference between classification and recommendation?
2. What is a ranking system, and what signals might it use?
3. What is one risk in recommendation or ranking systems?
