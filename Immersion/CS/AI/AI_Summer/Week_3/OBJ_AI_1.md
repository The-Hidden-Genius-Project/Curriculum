<img src="https://github.com/Hgp-GeniusLabs/Curriculum/blob/10734f2c827128dde773ea4f266d154d46977866/Org-Wide/Assets/hgp_logo_original.png" width="150"/>

# Lesson Plan: What Is Object Detection? Your First Detector

## **Duration:**
2.5 hours (150 minutes)

## **Lesson Overview:**
This lesson introduces geniuses to the concept of object detection, its importance, and real-world applications. Geniuses experience the core idea through a physical color hunt and then build their first basic color-based detector in Python using OpenCV.

## **Objectives:**
- Understand what object detection is and why it matters.
- Learn about color-based detection as a foundation for object detection.
- Use OpenCV and Python to spot colored objects in images.
- Reflect on the limitations and challenges of basic detection methods.

## **Materials:**
- Colored objects placed around classroom
- Computers with Python, OpenCV, and numpy (`pip install opencv-python numpy`)
- Sample images with colorful objects (e.g., `classroom_objects.jpg`)
- Projector or screen for demonstration

## **Standards:**
- ISTE Standards: Computational Thinker, Innovative Designer
- CSTA Standards: 2-AP-13 (Use libraries), 3B-AP-21 (Develop software to solve problems)

## **Lesson Activity:**

### 1. **Introduction & Physical Activity: "Classroom Color Hunt" (Time: 30 minutes)**
   - **Objective:** Experience detection by physically searching for objects of a target color.
   - Place colored objects around the room.
   - Assign each genius/team a “target color.”
   - Geniuses gather as many objects of their assigned color as possible within two minutes.
   - **Debrief:** Was it easy or hard? What cues did you use? How do lighting, shadows, or nearby colors affect your search?

### 2. **Code Along (Step-by-step, 60 min): "Spot the Red Marker"**
   - **Objective:** Use OpenCV to detect objects of a specific color (red) in an image.
   - Ensure all geniuses have installed OpenCV and numpy.
   - **a) Load and Display an Image:**
     ```python
     import cv2
     img = cv2.imread("classroom_objects.jpg") # Use any colorful photo
     cv2.imshow("Original", img)
     cv2.waitKey(0)
     cv2.destroyAllWindows()
     ```
   - **b) Convert to HSV and Threshold:**
     ```python
     hsv = cv2.cvtColor(img, cv2.COLOR_BGR2HSV)
     # Red is tricky, as its hue wraps at 180 degrees!
     lower_red1 = (0, 120, 70)
     upper_red1 = (10, 255, 255)
     lower_red2 = (170, 120, 70)
     upper_red2 = (180, 255, 255)
     mask1 = cv2.inRange(hsv, lower_red1, upper_red1)
     mask2 = cv2.inRange(hsv, lower_red2, upper_red2)
     mask = mask1 | mask2
     cv2.imshow("Just Red", mask)
     cv2.waitKey(0)
     cv2.destroyAllWindows()
     ```
   - **c) Extract, Find, and Draw the Red Objects:**
     ```python
     import numpy as np
     output = cv2.bitwise_and(img, img, mask=mask)
     contours, _ = cv2.findContours(mask, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
     for cnt in contours:
         area = cv2.contourArea(cnt)
         if area > 200:
             x, y, w, h = cv2.boundingRect(cnt)
             cv2.rectangle(output, (x, y), (x + w, y + h), (0, 255, 0), 2)
             cv2.putText(output, "Red Object", (x, y - 10), cv2.FONT_HERSHEY_SIMPLEX, 0.5, (0,255,0), 2)
     cv2.imshow("Detected Red Objects", output)
     cv2.waitKey(0)
     cv2.destroyAllWindows()
     ```

### 3. **Guided Practice & Mini Project (45 min): Choose Your Color Detector**
   - **Objective:** Practice object detection for other colors and multi-color detection.
   - Each genius picks a new color (e.g., blue, green, yellow) and adapts the code to detect objects of that color in a new image.
   - Advanced: Try detecting two colors at once—can the code be modified to handle more than one target?

### 4. **Reflection & Sharing (15 min):**
   - **Objective:** Share results and reflect on challenges.
   - Discuss: What did your detector find? What confused or “fooled” your color detector (shadows, lighting changes, reflections)?
   - What could improve detection? (Better color ranges, handling lighting, more advanced algorithms.)

## **Assessment:**
- Participation in the color hunt and discussion.
- Completion of the code-along, displaying at least one detected color in an image.
- Mini project submission: Successful code and result for detecting a different color (or two!).
- Reflection and sharing in group discussion.

## **Extra Activities:**
- Make a slideshow of detected objects for the class.
- Explore shape or size filtering (e.g., find only large blue objects).
- Try real-time detection using a webcam feed (cv2.VideoCapture).

## **Reflection / Takeaways:**
- What worked well: Hands-on searching made detection intuitive; geniuses enjoyed making the code “see” colors.
- Improvements: Provide backup image files; some may need modified color ranges for accuracy.
- Next time: Preview more advanced detection methods (e.g., neural networks, YOLO) for inspiration!
