<img src="https://github.com/Hgp-GeniusLabs/Curriculum/blob/10734f2c827128dde773ea4f266d154d46977866/Org-Wide/Assets/hgp_logo_original.png" width="150"/>

# Lesson Plan: Putting it All Together: Generative Storytelling App

## **Duration:**
3 hours (180 minutes)

## **Lesson Overview:**
In this capstone lesson, geniuses will combine text generation and basic visuals to build their own generative storytelling app. Geniuses will craft stories automatically, illustrate them with Turtle graphics, and present their projects to the class, connecting creative writing and art with code.

## **Objectives:**
- Combine text and image generation in a single project.
- Use user or custom input to drive generative content.
- Build and present an Auto Storytelling App as a final project.
- Reflect on how text and visuals enhance storytelling together.

## **Materials:**
- Computers with VSCode, Python (with markovify and turtle installed)
- Previous story corpora or new short text samples
- Projector/display for class sharing
- Drawing tablets or paper (optional, for drafts)

## **Standards:**
- ISTE Standards: Innovative Designer, Creative Communicator
- CSTA Standards: 2-AP-10 (Use libraries), 3A-AP-20 (Collaborate on projects)

## **Lesson Activity:**

### 1. **Introduction & Physical Activity: "Pass the Story, Draw the Scene" (Time: 30 minutes)**
   - **Objective:** Connect text and image generation in a group-creative game.
   - Each genius writes a sentence to build a group story.
   - Each then draws a doodle representing their sentence.
   - Combine sentences and doodles into a comic-strip sequence.
   - **Debrief:** How do the pictures change/expand the story? How are words and images related in storytelling?

### 2. **Code Along: Build a Generative Story App (Time: 60 minutes)**
   - **Objective:** Code a program to automatically generate and illustrate stories.
   - Ensure all geniuses have markovify and turtle installed.
   - **Text Generation (Markovify):**
     ```python
     import markovify

     corpus = """Once upon a time, there was a dragon who loved puzzles. Every morning, the dragon would fly over the village. The villagers admired its shimmering scales. One day, the dragon made a new friend."""

     model = markovify.Text(corpus)
     story = []
     for _ in range(4):
         sent = model.make_sentence()
         if sent:
             story.append(sent)

     print("Story:")
     for s in story:
         print(s)
     ```
   - **Simple Visuals (Turtle) for Each Sentence:**
     ```python
     import turtle
     import random

     def draw_scene(sentence):
         t = turtle.Turtle()
         t.speed(0)
         t.screen.bgcolor("white")
         if "dragon" in sentence:
             t.color("red", "orange")
             t.begin_fill()
             for _ in range(2):
                 t.circle(50,90)
                 t.circle(50//2,90)
             t.end_fill()
             t.penup()
             t.goto(t.xcor() + 100, t.ycor())
             t.pendown()
             t.color("black")
         elif "village" in sentence or "villagers" in sentence:
             t.color("green")
             for _ in range(4):
                 t.penup()
                 t.goto(random.randint(-200, 200), random.randint(-100, 100))
                 t.pendown()
                 t.begin_fill()
                 for _ in range(4):
                     t.forward(30)
                     t.right(90)
                 t.end_fill()
         elif "friend" in sentence:
             t.color("blue")
             t.penup()
             t.goto(-100,0)
             t.pendown()
             t.circle(40)
         else:
             t.color(random.choice(["purple", "yellow", "brown"]))
             for _ in range(random.randint(3, 6)):
                 t.forward(60)
                 t.right(360 // random.randint(3, 6))
         t.hideturtle()

     # Draw visualization for each sentence
     for sent in story:
         draw_scene(sent)
     turtle.done()
     ```
   - Geniuses can experiment by customizing how scenes are drawn for different keywords!

### 3. **Guided Practice & Mini Project: Personalized Generative Storybook (Time: 45 minutes)**
   - **Objective:** Create a wholly original generative storybook by combining custom stories and visuals.
   - Geniuses select their own mini-corpus (from their former work or new ideas).
   - Update Markovify input to use their sentences.
   - Expand the `draw_scene()` function to visualize at least two specific story words/themes.
   - Run the script and generate a unique, personal illustrated storybook!

### 4. **Project Sharing & Reflection (Time: 30 minutes)**
   - **Objective:** Practice public speaking and reflective thinking; connect code, text, and art.
   - Each genius presents their generative storybook, sharing how their code connects text themes to visuals.
   - Discuss: What makes some stories and pictures work especially well together? What could make it more impressive (e.g., advanced AI models or more complex drawing)?
   - Brainstorm additional features (animation, user choices, more detailed illustrations).

## **Assessment:**
- Participation in story/doodle exercise.
- Completion of code-along and working generative storytelling app.
- Submission and sharing of personalized storybook code and output.
- Quality of presentation: How clearly does the genius connect visuals to generated story themes?

## **Extra Activities:**
- Save each visual as a separate image (`t.getscreen().getcanvas().postscript(file="sceneX.ps")`).
- Add user input for new story elements or drawing styles.
- Animate scenes or show transitions between story panels.

## **Reflection / Takeaways:**
- What worked well: Geniuses saw the power and fun in combining words and art; great creativity in matching pictures to stories.
- Improvements: Allow more time for tuning drawing code and debugging; consider small teams for collaborative books.
- Next time: Introduce advanced text-to-image models or libraries for richer visuals and better story cohesion.
