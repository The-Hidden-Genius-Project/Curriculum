<img src="https://github.com/Hgp-GeniusLabs/Curriculum/blob/10734f2c827128dde773ea4f266d154d46977866/Org-Wide/Assets/hgp_logo_original.png" width="150"/>

# Lesson Plan: Classical Detection (Pre-Deep Learning)

## **Duration:**
2.5 hours (150 minutes)

## **Lesson Overview:**
This lesson introduces geniuses to classic object-detection approaches predating deep learning, specifically Haar cascades and template matching. Through hands-on activities and practical coding, geniuses compare template-based and rule-based detection techniques with modern approaches.

## **Objectives:**
- Explore and understand classic, rule-based object detection methods.
- Implement Haar cascade-based face detection and template matching with OpenCV.
- Compare strengths and limitations of classical techniques against deep learning.
- Reflect on real-world applications and challenges.

## **Materials:**
- Small paper object "templates" for the activity
- Real classroom objects similar to templates
- Computers with Python and OpenCV
- Sample images: `faces.jpg`, `book_template.jpg`, and class-taken photos
- Projector or display for demonstration

## **Standards:**
- ISTE Standards: Computational Thinker, Innovative Designer
- CSTA Standards: 2-AP-13 (Use libraries), 3B-AP-21 (Develop software to solve problems)

## **Lesson Activity:**

### 1. **Introduction & Physical Activity: "Template Tag" (Time: 30 minutes)**
   - **Objective:** Understand template matching by hands-on puzzle activity.
   - Teams are given cut-out paper "templates" (small object pictures).
   - Geniuses must quickly match these to real-world objects in the classroom, much like visual template matching.
   - Debrief: What cues helped you match? What if the real object was rotated, resized, or partly hidden?

### 2. **Code Along (60 min): "Classic Face Detector & Template Matching"**
   - **Objective:** Use OpenCV to apply classical detection algorithms.
   - **a) Haar Cascade Face Detection:**
     ```python
     import cv2
     cascade_path = cv2.data.haarcascades + 'haarcascade_frontalface_default.xml'
     face_cascade = cv2.CascadeClassifier(cascade_path)
     img = cv2.imread("faces.jpg")
     gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
     faces = face_cascade.detectMultiScale(gray, 1.1, 4)
     for (x, y, w, h) in faces:
         cv2.rectangle(img, (x, y), (x + w, y + h), (0, 255, 255), 2)
     cv2.imshow("Detected Faces", img)
     cv2.waitKey(0)
     cv2.destroyAllWindows()
     ```
   - **b) Simple Template Matching Example:**
     ```python
     import numpy as np
     template = cv2.imread("book_template.jpg", 0)
     tw, th = template.shape[::-1]
     res = cv2.matchTemplate(gray, template, cv2.TM_CCOEFF_NORMED)
     threshold = 0.7
     loc = np.where(res >= threshold)
     for pt in zip(*loc[::-1]):
         cv2.rectangle(img, pt, (pt[0] + tw, pt[1] + th), (255, 0, 0), 2)
     cv2.imshow("Template Detected", img)
     cv2.waitKey(0)
     cv2.destroyAllWindows()
     ```

### 3. **Guided Practice & Mini Project (45 min): Custom Template or Cascade Detector**
   - **Objective:** Apply classic detection to new images and diverse objects.
   - Geniuses try template or cascade detection with a classroom photo of their choice (friends, books, objects, etc.).
   - Explore what objects are easy to detect and what cases fail.

### 4. **Reflection & Sharing (15 min):**
   - **Objective:** Recognize the strengths and weaknesses of classical detection.
   - Discuss: When do Haar cascades and template matching work well? What do they miss—rotation, scale, lighting differences?
   - How do these methods compare to modern (deep learning) techniques covered next?

## **Assessment:**
- Participation in the template tag matching activity.
- Successful code run: face detection and template matching using OpenCV.
- Mini project: Applying detection to a custom classroom photo and sharing results.
- Reflection and critical class discussion.

## **Extra Activities:**
- Tune Haar cascade parameters for better or worse results.
- Try template matching with rotated or scaled templates and observe failures.
- Research: Find out how advanced OpenCV object detectors (YOLO, SSD) improve on these methods.

## **Reflection / Takeaways:**
- What worked well: Template tag activity made the limitations of classical methods obvious and relatable; clear demonstration of detection in code.
- Improvements: Provide images likely to challenge classic detectors (different angles, occlusions); prep troubleshooting tips for Haar/template errors.
- Next time: Directly contrast with neural network-based approaches, showing real-world object detection progress.
