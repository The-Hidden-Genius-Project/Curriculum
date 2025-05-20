<img src="https://github.com/Hgp-GeniusLabs/Curriculum/blob/10734f2c827128dde773ea4f266d154d46977866/Org-Wide/Assets/hgp_logo_original.png" width="150"/>

# Lesson Plan: What Is AI? — The Human Robot Game

## **Duration:**
2.5 hours (150 minutes)

## **Lesson Overview:**
This lesson introduces the foundational concept of artificial intelligence in a fun, practical way. Geniuses learn the definitions and differences among AI, supervised, and unsupervised learning. Through a human robot activity and hands-on Python coding, geniuses experience the limitations of simple rule-based systems and begin thinking about what it means for a "machine" to learn.

## **Objectives:**
- Understand what AI is and what it is not.
- Differentiate between supervised and unsupervised learning.
- Practice "training" a classmate as a human robot to simulate programming and learning.
- Build a simple rule-based classifier using Python, and identify its limitations.

## **Materials:**
- Paper, pencils for folding or drawing
- Computers with Python and any code editor (e.g., VSCode)
- Projector/display for demonstration
- Optional: props for more drawing/folding challenges

## **Standards:**
- ISTE Standards: Computational Thinker, Empowered Learner
- CSTA Standards: 1B-AP-09 (Create programs), 2-AI-05 (Compare human and machine intelligence)

## **Lesson Activity:**

### 1. **Introduction & Physical Activity: "Human Robots" (Time: 30 minutes)**
   - **Objective:** Explore the literal, step-by-step nature of computer "intelligence."
   - In pairs, geniuses alternate: one gives detailed instructions (how to fold a paper airplane or draw a specific object), the other acts strictly as a "robot."
   - Swap, repeat, and reflect on what instructions created confusion or success.
   - **Discussion:** In what ways is "learning from humans" similar to how AI is trained? Where is human flexibility better or worse?

### 2. **Code Along (60 min): "Name That Fruit"**
   - **Objective:** Build a Python rule-based classifier; experience the limits of explicit rules.
   - Code sample:
     ```python
     # "Fruit classifier" – no real ML yet!
     fruit_features = [
         {"color": "red", "size": "small"},  # cherry
         {"color": "yellow", "size": "large"},  # banana
     ]
     fruit_names = ["cherry", "banana"]

     user_color = input("Fruit color? ")
     user_size = input("Fruit size? ")

     for i, f in enumerate(fruit_features):
         if f["color"] == user_color and f["size"] == user_size:
             print(f"Is it a {fruit_names[i]}?")
     ```
   - Let students add more fruits/features, testing the rule-based design.
   - Where does the code break? What features are missing for other fruit?

### 3. **Guided Practice & Mini Project (45 min): Build Your Fruit Quiz**
   - **Objective:** Personalize rule-based "AI" thinking for other categories.
   - Each genius creates a classifier for a group they enjoy (cars, animals, candy, etc.) with distinct features.
   - Trade quizzes and see if classmates can "fool" each other's AI!

### 4. **Share & Reflect (15 min):**
   - **Objective:** Critically recognize the limits and potential of rule-based "AI."
   - What did your program not know? Was it difficult to anticipate every possibility? What is hard to describe in rules?
   - Discuss: What would happen as more options (or ambiguity) are added? Why might learning from examples (supervised) be more scalable?

## **Assessment:**
- Active participation in the physical activity and discussion.
- Completion of the simple classifier code and experimentation.
- Mini project: completed classifier script for a chosen object group
- Thoughtful reflection on rule-based limitations in group sharing.

## **Extra Activities:**
- Let users type unknown or ambiguous values to discover "edge cases."
- Work in pairs to develop the largest possible feature set for their classifier.
- Research/Brainstorm: Where do humans still outperform machines at learning?

## **Reflection / Takeaways:**
- What worked well: Geniuses experienced firsthand the challenges of literal machine following, and the importance of precise (or adaptable) instructions.
- Improvements: Encourage a wider variety of object group classifiers; prep discussion questions about "real AI."
- Next time: Bridge into using true machine learning techniques for learning from data.
