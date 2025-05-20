<img src="https://github.com/Hgp-GeniusLabs/Curriculum/blob/10734f2c827128dde773ea4f266d154d46977866/Org-Wide/Assets/hgp_logo_original.png" width="150"/>

# Lesson Plan: Manual Boxes—Drawing and Labeling Objects

## **Duration:**
2.5 hours (150 minutes)

## **Lesson Overview:**
This lesson teaches geniuses the importance and skill of drawing bounding boxes and annotating objects for machine learning and computer vision. Through hands-on activities and coding, geniuses learn the basics of annotation, a critical process for training and evaluating AI models.

## **Objectives:**
- Understand the concept and purpose of bounding boxes.
- Draw bounding boxes and apply labels programmatically with OpenCV.
- Practice manual annotation for use in AI datasets.
- Reflect on why precise labeling matters for model accuracy.

## **Materials:**
- Masking tape and sticky notes for each team
- Classroom objects for framing
- Cameras or smartphones to take classroom photos
- Computers with Python and OpenCV
- Sample photo (`classroom_objects.jpg`)
- Projector or display for demonstration

## **Standards:**
- ISTE Standards: Computational Thinker, Innovative Designer
- CSTA Standards: 2-AP-13 (Use libraries), 3B-AP-21 (Develop software to solve problems)

## **Lesson Activity:**

### 1. **Introduction & Physical Activity: "Tape Box Parade" (Time: 30 minutes)**
   - **Objective:** Experience the process of identifying, isolating, and labeling objects.
   - Teams use masking tape to outline (frame) classroom objects on desks.
   - Label each object with sticky notes (name the object).
   - Debrief: Did everyone choose the same boxes and labels? Where did teams differ? Why?

### 2. **Code Along (60 min): "Mark the Objects"**
   - **Objective:** Create bounding boxes and annotations in code, mirroring the manual activity.
   - **a) Load an Image:**
     ```python
     import cv2
     img = cv2.imread("classroom_objects.jpg")
     ```
   - **b) Draw Bounding Boxes and Labels:**
     ```python
     boxes = [
         {"coords": (30, 50, 80, 120), "label": "Book"},
         {"coords": (100, 30, 160, 90), "label": "Cup"}
     ]
     for box in boxes:
         x1, y1, x2, y2 = box["coords"]
         color = (255, 0, 0)
         cv2.rectangle(img, (x1, y1), (x2, y2), color, 2)
         cv2.putText(img, box["label"], (x1, y1-8), cv2.FONT_HERSHEY_SIMPLEX, 0.7, color, 2)
     cv2.imshow("Labeled Objects", img)
     cv2.waitKey(0)
     cv2.destroyAllWindows()
     ```
   - **c) Label Many Boxes from a List (Challenge):**
     - Add three more objects and labels to the `boxes` list and repeat drawing and annotation.

### 3. **Guided Practice & Mini Project (45 min): Personal Annotation**
   - **Objective:** Practice camera-to-code annotation workflow.
   - Geniuses take a new classroom photo with their camera/phone.
   - They write a Python script to annotate at least three objects in their own photo, saving the output image with bounding boxes and labels for each.

### 4. **Reflection & Sharing (15 min):**
   - **Objective:** Understand the importance of accurate annotation.
   - Share annotated images and discuss: What was hard about choosing precise box coordinates or labels?
   - Brainstorm: Why must data annotation for AI be so accurate? What happens if it isn't?

## **Assessment:**
- Participation in the tape and sticky note annotation exercise.
- Successful code run with multiple (at least five) boxes and labels on the sample image.
- Mini project: unique photo annotated with at least three objects, output image demonstrated.
- Reflection and thoughtful discussion on annotation importance.

## **Extra Activities:**
- Explore different colors for each type of object.
- Try drawing bounding boxes using live webcam images.
- Research open-source annotation tools (e.g., LabelImg) and try annotating with them.

## **Reflection / Takeaways:**
- What worked well: Physical annotation activity made labeling and bounding box concepts tangible.
- Improvements: Prepare images with varying object density and overlap for challenge.
- Next time: Connect to real datasets (COCO, Pascal VOC) and demo annotation formats.
