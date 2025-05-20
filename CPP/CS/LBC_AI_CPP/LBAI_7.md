<img src="https://github.com/Hgp-GeniusLabs/Curriculum/blob/10734f2c827128dde773ea4f266d154d46977866/Org-Wide/Assets/hgp_logo_original.png" width="150"/>

# Lesson Plan: Meme Machine—Generative Visual Fun

## **Duration:**
2.5 hours (150 minutes)

## **Lesson Overview:**
This lesson invites geniuses to explore the creative side of AI in generating and remixing images. Through playful mashup drawings and Python image editing, students learn the basics of visual blending, meme creation, and reflect on both the fun and the potential risks of generative visual AI.

## **Objectives:**
- Understand how AI and code can create and remix visual media.
- Blend and overlay images programmatically with Python.
- Explore creative and ethical aspects of meme generation and image remixing.
- Reflect on the power and misuse of deepfakes and generative visuals.

## **Materials:**
- Computers with Python and Pillow (`pip install pillow`)
- Sample images (e.g., `cat.jpg`, `robot.jpg`)
- Paper and pens for drawing activities
- Projector/display for sharing and discussion

## **Standards:**
- ISTE Standards: Innovative Designer, Creative Communicator, Digital Citizen
- CSTA Standards: 2-AP-13 (Use libraries), 3A-ML-02 (Discuss creative and ethical impacts of ML/AI)

## **Lesson Activity:**

### 1. **Introduction & Physical Activity: "Mashup Drawing" (Time: 30 minutes)**
   - **Objective:** Spark creativity and understand the concept of blending two sources.
   - In teams, geniuses pick two famous characters (real or fictional) and combine them into one mashup drawing (e.g., "cat + robot," "Einstein + clown").
   - Share with class. What makes a mashup funny or strange?

### 2. **Code Along (60 min): Pic-to-Pic Remix with Pillow**
   - **Objective:** Use Python to blend and caption images, making digital mashups.
   - Sample code:
     ```python
     from PIL import Image, ImageDraw, ImageFont

     img1 = Image.open("cat.jpg").resize((256,256))
     img2 = Image.open("robot.jpg").resize((256,256))
     blended = Image.blend(img1, img2, alpha=0.4)
     blended.save("catrobot.png")
     blended.show()
     ```
   - Add funny captions using `ImageDraw` and `ImageFont`; experiment with different alpha blending.
   - Discuss: How could code make these mashups even more interesting?

### 3. **Guided Practice & Mini Project (45 min): Make a Meme**
   - **Objective:** Practice creative remixing and meme design skills.
   - Geniuses create their own meme: overlay images, add jokes/captions, blend faces, or remix visual styles.
   - Save and present the creation to class.

### 4. **Share & Reflect (15 min):**
   - **Objective:** Explore reactions and raise awareness on ethical issues.
   - Which remixes were the most hilarious or clever?
   - Discuss: How can visual remixing and deepfakes be misused? Where should we set boundaries as creators?

## **Assessment:**
- Participation in the drawing mashup and coding exercises.
- Mini project: creation, saving, and presentation of a unique meme.
- Group reflection on both fun and risks of image generation tech.

## **Extra Activities:**
- Try animating transitions between images or faces.
- Remix memes with multiple overlays or compositing tricks.
- Research: Find examples of real-life deepfakes and discuss societal risks/benefits.

## **Reflection / Takeaways:**
- What worked well: Geniuses had fun both drawing by hand and using code; group memes sparked laughter and critical thinking.
- Improvements: Give tips on finding (or pre-selecting) clear, copyright-safe images.
- Next time: Preview ML-powered face swaps or style transfer techniques for deeper creative projects.
