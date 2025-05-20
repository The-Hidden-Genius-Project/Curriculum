<img src="https://github.com/Hgp-GeniusLabs/Curriculum/blob/10734f2c827128dde773ea4f266d154d46977866/Org-Wide/Assets/hgp_logo_original.png" width="150"/>

# Lesson Plan: Deploying Your Generative AI (Web App Basics)

## **Duration:**
2.5 hours (150 minutes)

## **Lesson Overview:**
In this lesson, geniuses will learn the basics of deploying AI projects as simple web apps. Through a collaborative activity and hands-on coding with Flask, geniuses will create a basic web interface for a generative text or art model and gain understanding of how users interact with AI online.

## **Objectives:**
- Learn how a web app connects users to AI models.
- Understand user input/output flows through web requests.
- Build a basic web interface for a generative AI model using Flask.
- Explore the fundamentals of deploying AI models for others to use.

## **Materials:**
- Computers with Python, VSCode, and Flask (`pip install flask`)
- Existing generative models (Markovify, Turtle art, or similar)
- Internet access
- Optional: Accounts for Heroku, Replit, or similar hosting

## **Standards:**
- ISTE Standards: Innovative Designer, Creative Communicator
- CSTA Standards: 2-AP-13 (Use libraries), 3A-AP-22 (Develop and deploy software)

## **Lesson Activity:**

### 1. **Introduction & Physical Activity: "Build a Human Website" (Time: 30 minutes)**
   - **Objective:** Model and demystify how web apps process requests via physical simulation.
   - Assign geniuses the roles: user, web server, database, AI model.
   - The "user" writes a request; the "server" passes it to "AI model" or "database" as appropriate, then sends result back to the "user."
   - Variations: Have a slow server, lost requests, or edited notes.
   - **Debrief:** What was confusing or slow? What can go wrong in the chain?

### 2. **Code Along: Simple Flask Web Server (Time: 60 minutes)**
   - **Objective:** Build a basic web interface to a generative model using Flask.
   - Install Flask; ensure Markovify (or other model) is ready.
   - Walk through this quote-generating web app:
     ```python
     from flask import Flask, request, render_template_string
     import markovify

     app = Flask(__name__)

     model = markovify.Text("Here is a great day. Try your best. Keep learning. Coding for fun!")

     @app.route('/', methods=['GET', 'POST'])
     def home():
         sentence = ""
         if request.method == 'POST':
             sentence = model.make_sentence()
         return render_template_string('''
             <form method="post">
                 <button type="submit">Generate Quote</button>
             </form>
             <p>{{sentence}}</p>
         ''', sentence=sentence)

     if __name__ == "__main__":
         app.run(debug=True)
     ```
   - Demonstrate how input from the browser travels to the Flask app, calls the AI, then returns output.

### 3. **Guided Practice & Mini Project: "Web Story App" (Time: 45 minutes)**
   - **Objective:** Extend and personalize a web interface to a generative AI model.
   - Each genius adapts their own generative model—either a text story generator (Markovify) or visual art generator (Turtle, by saving images)—to a Flask web interface.
   - Optionally, geniuses can upload/download images or allow users to customize aspects of the generation.

### 4. **Wrap-up & Discussion (Time: 15 minutes)**
   - **Objective:** Reflect on new skills and possibilities.
   - What more could you do with this web app? How might you share it or allow more users?
   - Brief intro to deployment: mention services like Heroku or Replit, and the basics of "hosting" a Flask app online.

## **Assessment:**
- Participation in human website simulation and class discussion.
- Functioning Flask app generating text or art from a web page.
- Mini project submission and demonstration of a web-facing generative model.

## **Extra Activities:**
- Add user input fields to control prompt or generation options.
- Style the web page using HTML/CSS templates.
- Research: What are public demo sites for language or art models? What features do they share?

## **Reflection / Takeaways:**
- What worked well: The acting-out activity clarified behind-the-scenes steps; coding a real web app was empowering.
- Improvements: Encourage pair or group debugging; supply a short checklist for common Flask issues.
- Next time: Spend more time on deployment or try multi-user features (sessions, login, etc.).
