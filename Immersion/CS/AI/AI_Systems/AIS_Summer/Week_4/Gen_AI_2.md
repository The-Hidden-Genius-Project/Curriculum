<img src="https://github.com/Hgp-GeniusLabs/Curriculum/blob/10734f2c827128dde773ea4f266d154d46977866/Org-Wide/Assets/hgp_logo_original.png" width="150"/>

# Lesson Plan: Images & Generative Art with AI

## **Duration:**
2.5 hours (150 minutes)

## **Lesson Overview:**
This lesson introduces geniuses to the concepts of image generation and generative art using AI. Geniuses will explore how neural networks can be used to create images, understand the concept of generative transformation, and create their own abstract art using Python's Turtle graphics and randomness.

## **Objectives:**
- Learn about image generation and AI art.
- Understand the basics of how neural networks process and generate images.
- Generate abstract art pictures using Python and randomness.
- Reflect on the creative process and its relationship to how AI "creates".

## **Materials:**
- Computers with Python (Turtle graphics and numpy installed)
- VSCode or similar code editor
- Pre-selected source images for activity
- Projector/display for demonstrations
- Handouts or examples of neural network-generated art (optional)
- Access to simple online tools to convert .ps files to .png (optional)

## **Standards:**
- ISTE Standards for Students: Innovative Designer, Computational Thinker, Creative Communicator.
- CSTA K-12 Computer Science Standards: 1B-AP-09 (Create programs), 1B-CS-02 (Use models and simulations).

## **Lesson Activity:**

### 1. **Introduction (Time: 10 minutes)**
   - **Objective:** Introduce image generation and AI art concepts.
   - Slides
   - Briefly show examples of AI-generated images/art.
   - Ask: How do you think a computer could "draw" something? Discuss transformations in art and memory.

### 2. **Physical Activity: "Picture Telephone" (Time: 30 minutes)**
   - **Objective:** Experience transformation and generative processes.
   - Show a genius a picture for 10 seconds; they must draw it from memory.
   - Their drawing is passed to the next genius, who redraws it—not seeing the original.
   - Continue for 4 rounds.
   - Compare the final image to the original; discuss:
     - How did information change at each stage?
     - How is this similar to how neural networks generate outputs?
     - What kinds of patterns or distortions appeared?

### 3. **Direct Instruction & Code Along: Generate Abstract Art with Pycasso (Time: 60 minutes)**
   - **Objective:** Learn to write simple generative art programs and understand randomness in AI art.
   - Ensure all genius have Python’s Turtle graphics library and numpy installed.
   - Guide geniuses to create a new file `generative_art.py` in VSCode.
   - **Sample code:**
     ```python
     import turtle
     import random

     screen = turtle.Screen()
     t = turtle.Turtle()
     t.speed(0)

     colors = ['red', 'blue', 'green', 'orange', 'purple', 'yellow']

     for i in range(30):
         t.color(random.choice(colors))
         size = random.randint(50, 200)
         angle = random.randint(30, 180)
         t.forward(size)
         t.right(angle)

     screen.mainloop()
     ```
   - Customize: Change the list of colors, range of angles, or number of lines and observe the effect.

### 4. **Guided Practice: Mini Project – "AI Doodle Generator" (Time: 45 minutes)**
   - **Objective:** Apply creativity and technical skills to generate unique images.
   - Each genius writes a function to generate a different pattern (e.g., circles, stars, zig-zags) using randomness and Turtle graphics.
   - **Challenge:** Save their output as an image using:
     ```python
     canvas = screen.getcanvas()
     canvas.postscript(file="my_doodle.ps")
     ```
     (Optional: Use an online converter or PIL to turn .ps into .png)
   - Share and discuss doodles with peers.

### 5. **Closure & Discussion (Time: 15 minutes)**
   - **Objective:** Reflect on the generative process and relate it to AI creation.
   - Discuss how randomness in their programs relates to randomness in AI-generated art.
   - Share interesting emergent patterns and discoveries.
   - Q&A and brief preview of next lesson.

## **Assessment:**
- Participation in "Picture Telephone" and discussion.
- Completion of code-along abstract art generator.
- Submission of a unique "AI doodle" image or pattern.
- Engagement during sharing and reflection.

## **Extra Activities:**
- Create a gallery of genius doodles.
- Experiment with more complex patterns or animations.
- Research and report on a famous generative artist or modern AI art technique.

## **Reflection / Takeaways:**
- What worked well: Physical activity brought out important ideas about transformation and abstraction; geniuses were excited to create unpredictable art.
- Improvements: Some geniuses may struggle with saving images—offer extra support or alternate workflows.
- Next time: Scaffold code examples for more difficult patterns, and provide visuals of neural network "layers" for analogy with the telephone game.
