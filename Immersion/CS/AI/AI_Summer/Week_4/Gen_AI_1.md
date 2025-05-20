<img src="https://github.com/Hgp-GeniusLabs/Curriculum/blob/10734f2c827128dde773ea4f266d154d46977866/Org-Wide/Assets/hgp_logo_original.png" width="150"/>

# Lesson Plan: Intro to Generative AI & Text Generation

## **Duration:**
2.5 hours (150 minutes)

## **Lesson Overview:**
This lesson introduces students to the basics of generative AI and text generation. Students will explore how machines learn to generate text, participate in a physical activity to simulate prediction, receive hands-on experience with Python and VSCode, and build their own random story maker using the Markovify library.

## **Objectives:**
- Understand what generative AI is and discuss real-world applications.
- Explore how machines learn from data to generate text.
- Gain familiarity with Python, VSCode, and basic text generation concepts.
- Build and experiment with a simple text-generating program.

## **Materials:**
- Computers with VSCode and Python 3.8+ installed
- Internet connection
- Markovify library (to be installed via pip)
- Example text corpus for coding activity
- Student-selected sentences from books/shows
- Projector or display for demonstration

## **Standards:**
- ISTE Standards for Students: Computational Thinker, Innovative Designer, and Knowledge Constructor.
- CSTA K-12 Computer Science Standards: 1B-AP-09 (Create programs), 1B-AP-10 (Use libraries of code).

## **Lesson Activity:**

### 1. **Introduction (Time: 10 minutes)**
   - **Objective:** Set the context for the lesson; activate prior knowledge.
   - Introduce the concept of AI and generative AI, with examples (e.g., ChatGPT, AI art generators).
   - Quick discussion: What does "generating" mean in the context of computers? Where have you seen AI generate text, images, or music?

### 2. **Physical Activity: "Human Predictive Text" (Time: 30 minutes)**
   - **Objective:** Experience next-word prediction in a fun, physical way.
   - Arrange students in a circle. One starts with a word (e.g., "The"). Each student adds the next word to build a story, simulating how AI predicts the next word.
   - Continue around the circle twice to complete a story.
   - Discussion: How did you decide what word to add? What patterns did you notice?
   - Debrief: Relate the experience to how language models predict the next word based on context.

### 3. **Direct Instruction & Code Along (Time: 60 minutes)**
   - **Objective:** Introduce core concepts of text generation and guide students through building a basic text generator.
   - Ensure all students have VSCode and Python set up.
   - Introduce the Markovify library and how Markov chains work for text.
   - Guide students to create a Python file (text_generator.py), install Markovify, and run the sample code to generate sentences.
   - **Sample code:**
     ```python
     import markovify

     # Sample corpus
     text = """The sun sets over the hill. The boy looks at the stars. Night falls gently on the city. Dreams begin."""

     # Build the model
     model = markovify.Text(text)

     # Generate sentences
     for i in range(5):
         print(model.make_sentence())
     ```
   - Ask students to modify the text corpus and observe how the generated output changes.

### 4. **Guided Practice: Mini Project - Random Story Maker (Time: 45 minutes)**
   - **Objective:** Apply learned skills to a creative task with teacher support.
   - Each student gathers 10 sentences from a favorite book or show.
   - Feed these sentences into Markovify to generate 5 new sentences.
   - Output the generated sentences to a `.txt` file:
     ```python
     with open('my_generated_story.txt', 'w') as f:
         for i in range(5):
             sent = model.make_sentence()
             if sent:
                 f.write(sent + '\n')
     ```
   - Share and discuss results in class.

### 5. **Closure & Wrap-up Discussion (Time: 15 minutes)**
   - **Objective:** Summarize learning and assess understanding.
   - Recap: How does the model decide what to write? What are the strengths and limitations of this approach?
   - Q&A: Encourage students to reflect on the experience and ask questions.
   - Brief overview of next lesson topic.

## **Assessment:**
- Participation in the physical activity and discussion.
- Code-along completion (working text generator).
- Mini project: Submission and sharing of the generated `.txt` file with 5 sentences.
- Informal assessment via wrap-up discussion and questions.

## **Extra Activities:**
- Challenge: Expand the sentence corpus to see if more diverse stories are generated.
- Experiment with Markovify parameters (state_size, etc.).
- Combine sentences from multiple genres to create "mash-up" stories.

## **Reflection / Takeaways:**
- What worked well: Physical activity made next-word prediction tangible and fun; students enjoyed seeing unexpected outputs from their models.
- Improvement: Some students needed extra time with Python setup; consider pre-installation or a short VSCode walkthrough before class.
