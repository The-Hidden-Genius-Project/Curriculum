<img src="https://github.com/Hgp-GeniusLabs/Curriculum/blob/10734f2c827128dde773ea4f266d154d46977866/Org-Wide/Assets/hgp_logo_original.png" width="150"/>

# Lesson Plan: AI Art Studio—Create Cool Images with Diffusers

## **Duration:**
2.5 hours (150 minutes)

## **Lesson Overview:**
This lesson introduces geniuses to text-to-image AI and the creative power of tools like Stable Diffusion. By translating prompts into digital art, participants reflect on how words and models shape images, and compete to make the most creative artwork.

## **Objectives:**
- Understand how AI creates images from text descriptions.
- Use Python and the Diffusers library to generate digital art.
- Experiment with prompt design to change image style, color, or mood.
- Reflect on how prompt choices and AI “creativity” interact.

## **Materials:**
- Computers with Python and packages (`pip install diffusers transformers torch`)
- Projector/display for sharing works
- Paper and pencils for the drawing activity

## **Standards:**
- ISTE Standards: Innovative Designer, Creative Communicator
- CSTA Standards: 2-AP-13 (Use libraries), 3A-ML-02 (Describe and experiment with AI creative tools)

## **Lesson Activity:**

### 1. **Introduction & Physical Activity: "Drawing by Description" (Time: 30 minutes)**
   - **Objective:** Experience translating words to images as humans.
   - In pairs: One genius describes a picture; the other draws it, sight-unseen.
   - Compare the drawing to the original prompt—and each other’s interpretations.
   - Debrief: What prompts led to clear or wild differences? What was most/least helpful to the artist?

### 2. **Code Along (60 min): Using “Stable Diffusion”**
   - **Objective:** Generate AI art with text prompts.
   - Preparation: Students/teacher install needed packages:
     ```
     pip install diffusers transformers torch
     ```
   - Sample code:
     ```python
     from diffusers import StableDiffusionPipeline
     pipe = StableDiffusionPipeline.from_pretrained("CompVis/stable-diffusion-v1-4")
     pipe = pipe.to("cpu") # or "cuda" for GPU

     prompt = input("Describe any image you want: ")
     image = pipe(prompt).images[0]
     image.save("my_image.png")
     image.show()
     ```
   - Limit output resolution (e.g., 256x256) for slower computers.
   - Try sample prompts, tweaking style, color, or mood: “A robot painting a sunset, impressionist style,” “A cozy mountain cabin at night, pastel colors,” etc.

### 3. **Guided Practice & Mini Project (45 min): Art Prompt Contest**
   - **Objective:** Explore AI creativity, compare outputs.
   - Each genius writes a prompt and generates an image.
   - Share images and prompts with the group.
   - Class votes for: Wildest, weirdest, prettiest, and best match to prompt.

### 4. **Share & Reflect (15 min):**
   - **Objective:** Discuss how well the AI understood and interpreted prompts.
   - Which prompts led to the coolest or weirdest images?
   - What would you change to improve your next prompt or picture?

## **Assessment:**
- Participation in drawing-by-description and class discussion
- Successful generation of images from different prompts
- Mini project: image and prompt shared with class
- Reflections on prompt engineering and model limitations

## **Extra Activities:**
- Try changing image styles (“cartoon,” “realistic,” “van Gogh style”) and observe differences.
- Run the generator multiple times with the same prompt and see how images change.
- Research: Where else is AI art being used? (Games, ads, film)

## **Reflection / Takeaways:**
- What worked well: Drawing game showed real challenges of translation; AI art contest sparked fun competition and deep thinking.
- Improvements: Test model performance on slow laptops ahead of time; share example prompts for inspiration.
- Next time: Layer in more prompt features or try an online generator to compare results.
