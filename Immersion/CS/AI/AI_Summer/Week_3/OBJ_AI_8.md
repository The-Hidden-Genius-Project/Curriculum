<img src="https://github.com/Hgp-GeniusLabs/Curriculum/blob/10734f2c827128dde773ea4f266d154d46977866/Org-Wide/Assets/hgp_logo_original.png" width="150"/>

# Lesson Plan: Deploy & Demonstrate – Capstone Showcase

## **Duration:**
2.5 hours (150 minutes)

## **Lesson Overview:**
In this capstone lesson, geniuses will showcase and deploy their final object detection models through a web-based demonstration. Geniuses will share creative application ideas, learn to use Flask for real-time AI demos, and reflect on future possibilities for AI in the real world.

## **Objectives:**
- Present and test a working object detection model.
- Learn to serve and share AI results using Flask web apps.
- Imagine and pitch real-world AI solutions for school or community needs.
- Reflect on next steps and the future of object detection technology.

## **Materials:**
- Computers with Python, Flask, OpenCV, Ultralytics YOLO installed
- Data/models from previous lessons
- Projector or screen for presentations
- Template HTML file (for upload and image display)
- Peer evaluation sheets (optional)

## **Standards:**
- ISTE Standards: Creative Communicator, Innovative Designer
- CSTA Standards: 2-AP-13 (Use libraries), 3B-AP-21 (Develop software to solve problems)

## **Lesson Activity:**

### 1. **Introduction & Physical Activity: "Shark Tank Pitches" (Time: 30 minutes)**
   - **Objective:** Encourage entrepreneurial thinking and creative AI application.
   - Each team presents a novel application of object detection that could help the school or community.
   - Pitch the value, describe the target problem, and answer questions from classmates.
   - Vote or give feedback on most promising ideas.

### 2. **Code Along (60 min): "Build a Flask Demo"**
   - **Objective:** Deploy an object detection model as a simple web app.
   - Walk through creating and running a Flask server for image upload and prediction:
     ```python
     # In terminal: pip install flask
     from flask import Flask, render_template, request
     from ultralytics import YOLO
     import cv2
     import numpy as np

     app = Flask(__name__)
     model = YOLO('yolov8n.pt')

     @app.route("/", methods=["GET", "POST"])
     def home():
         result_img = None
         if request.method == "POST":
             f = request.files["image"]
             img_arr = np.frombuffer(f.read(), np.uint8)
             img = cv2.imdecode(img_arr, cv2.IMREAD_COLOR)
             results = model(img)
             results.save("static/predict.jpg")
             result_img = "static/predict.jpg"
         return render_template("index.html", result_img=result_img)

     if __name__ == "__main__":
         app.run(debug=True)
     ```
   - Save a simple file `templates/index.html` for the frontend, allowing file upload and displaying results.

### 3. **Guided Practice & Mini Project (45 min): Web/Notebook Demo**
   - **Objective:** Deploy and demonstrate a working model to peers.
   - Each genius sets up a Flask demo or Jupyter Notebook slideshow, showing their detector in action.
   - Peers upload images or watch a step-by-step walk-through, and ask questions about how it works.
   - Optional: Prepare a "live use" scenario or challenge for classmates to test.

### 4. **Reflection & Discussion (15 min):**
   - **Objective:** Discuss real-world impact and future directions.
   - What real applications could you build from here? What other fields might benefit from object detection?
   - Where would you improve or extend your demo/app next?
   - Closing celebration: Acknowledge each genius’s growth as a builder and innovator!

## **Assessment:**
- Participation in Shark Tank pitches and thoughtful Q&A.
- Completion and demonstration of a working Flask or notebook demo.
- Mini project presentation and ability to discuss/answer peer questions.
- Contribution to final reflection about applications and next steps.

## **Extra Activities:**
- Style the Flask web page (use Bootstrap, add logo, feedback forms).
- Try deploying on Replit, Heroku, or other web hosts for public access.
- Design a poster or webpage explaining their application for open house or family night.

## **Reflection / Takeaways:**
- What worked well: Genius excitement around real-world impact and seeing their AI “go live”.
- Improvements: Provide Flask template/HTML in advance; have a “demo gallery” for sharing apps.
- Next time: Add video demos, explore mobile/webcam deployment, or connect detection to robotics.
