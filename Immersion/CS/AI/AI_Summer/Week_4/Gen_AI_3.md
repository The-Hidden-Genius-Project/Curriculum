<img src="https://github.com/Hgp-GeniusLabs/Curriculum/blob/10734f2c827128dde773ea4f266d154d46977866/Org-Wide/Assets/hgp_logo_original.png" width="150"/>

# Lesson Plan: Machine Learning Foundations for Content Generation

## **Duration:**
2.5 hours (150 minutes)

## **Lesson Overview:**
This lesson introduces geniuses to the foundational concepts of machine learning (ML) for content generation. Through activities and coding, geniuses experience how ML can learn from data, discover hidden rules, and generate basic text using neural networks.

## **Objectives:**
- Learn about machine learning for generative tasks.
- Explore supervised learning and simple neural networks.
- Build and run a basic neural text generator using ML libraries.
- Understand and reflect on how input data affects ML output.

## **Materials:**
- Computers with Python, VSCode, and internet access
- TensorFlow and Keras libraries installed (`pip install tensorflow`)
- Sample text data for practice
- Projector or screen for demonstration and discussion

## **Standards:**
- ISTE Standards: Computational Thinker, Knowledge Constructor
- CSTA K-12 Computer Science Standards: 2-AP-10 (Use libraries), 3A-ML-02 (Discuss supervised learning)

## **Lesson Activity:**

### 1. **Introduction (Time: 10 minutes)**
   - **Objective:** Build curiosity about how machines can "learn" to generate language
   - Briefly introduce the concept of machine learning and how it's used for generation (music, images, text).
   - Ask: How is learning a rule from examples similar to learning in school or in games?

### 2. **Physical Activity: "Guess My Rule" (Time: 30 minutes)**
   - **Objective:** Experience how learning from examples and feedback works (supervised learning).
   - One genius is the "rule keeper" and picks a simple rule (e.g., "accepts words with >4 letters").
   - Other geniuses propose words; "rule keeper" gives accept/reject feedback.
   - After 10 attempts, class works together to guess the rule.
   - **Debrief:** Discuss how this mirrors ML: models try to discover rules from examples with labels.

### 3. **Direct Instruction & Code Along: Simple Neural Text Generator (Time: 60 minutes)**
   - **Objective:** Make a basic neural network to generate text, using ML concepts and Python.
   - Confirm all geniuses have TensorFlow & Keras installed.
   - Walk through the following steps:
     - Prepare character data.
     - Create and train a neural network.
     - Use the trained model to generate new character sequences.
   - **Sample code:**
     ```python
     import numpy as np
     from tensorflow import keras

     # Example dataset
     text = "hello world"
     chars = sorted(list(set(text)))
     char_to_ix = { ch:i for i,ch in enumerate(chars) }
     ix_to_char = { i:ch for i,ch in enumerate(chars) }

     X = np.zeros((len(text)-1, len(chars)))
     y = np.zeros((len(text)-1, len(chars)))
     for i in range(len(text)-1):
         X[i, char_to_ix[text[i]]] = 1
         y[i, char_to_ix[text[i+1]]] = 1

     model = keras.models.Sequential([
         keras.layers.Dense(32, input_shape=(len(chars),), activation='relu'),
         keras.layers.Dense(len(chars), activation='softmax')
     ])
     model.compile(loss='categorical_crossentropy', optimizer='adam')
     model.fit(X, y, epochs=200)

     # Generate text
     import random
     idx = random.randint(0, len(text)-2)
     input_char = text[idx]
     for i in range(10):
         x = np.zeros((1, len(chars)))
         x[0, char_to_ix[input_char]] = 1
         prediction = model.predict(x)[0]
         next_ix = np.argmax(prediction)
         next_char = ix_to_char[next_ix]
         print(next_char, end='')
         input_char = next_char
     print()
     ```
   - Geniuses run it, see results, and edit the input text.

### 4. **Guided Practice: Mini Project – "Custom Character Model" (Time: 45 minutes)**
   - **Objective:** Apply and experiment with ML-based text generation.
   - Geniuses select a short phrase (e.g., "Coding is fun!") as data.
   - Each genius adjusts the code, retrains the network, and generates new character sequences.
   - Encourage sharing output, comparing how different data changes the generated results.

### 5. **Closure & Discussion (Time: 15 minutes)**
   - **Objective:** Reflect on the process and connect code to real machine learning.
   - Discuss: How does the neural network "learn"? What tools did the genie use? How did results differ with different training data?
   - Q&A; connect to broader ideas in generative AI.

## **Assessment:**
- Participation in the physical rule-guessing activity and discussion.
- Successful execution of code-along neural text generator.
- Submission of mini project outputs (generated text from a chosen phrase).
- Observation of understanding through explanations and Q&A.

## **Extra Activities:**
- Explore making word-level predictions instead of character-level.
- Adjust the model (more layers, more units, fewer epochs) and record changes.
- Research: What is GPT and how does it improve on this concept?

## **Reflection / Takeaways:**
- What worked well: The "Guess My Rule" game made supervised learning highly intuitive; code demonstration was visual and engaging.
- Improvements: Allow extra time for package installation issues; provide "cheat sheet" for common Keras errors.
- Next time: Show a visualization of the model's predictions or probability outputs.
