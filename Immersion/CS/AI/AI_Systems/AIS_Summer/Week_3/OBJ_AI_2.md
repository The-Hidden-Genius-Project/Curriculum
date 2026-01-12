<img src="https://github.com/Hgp-GeniusLabs/Curriculum/blob/10734f2c827128dde773ea4f266d154d46977866/Org-Wide/Assets/hgp_logo_original.png" width="150"/>

# Lesson Plan: What Makes an Object? Edges & Contours

## **Duration:**
2.5 hours (150 minutes)

## **Lesson Overview:**
This lesson helps geniuses explore what defines an object in vision. Through sensory exploration and code, they learn how edges and contours help computers (and people!) detect objects, then use OpenCV to find boundaries in images.

## **Objectives:**
- Understand the role of edges and shapes in detecting objects.
- Use OpenCV to find and visualize edges and contours in images.
- Experiment with parameters to improve or adjust detection.
- Reflect on the challenges of mapping edges to actual objects.

## **Materials:**
- Blindfolds and various common objects for tactile activity
- Computers with Python and OpenCV installed
- Classroom images (`classroom_objects.jpg`) or geniuses’ own cellphone photos
- Projector or display for demos

## **Standards:**
- ISTE Standards: Computational Thinker, Innovative Designer
- CSTA Standards: 2-AP-13 (Use libraries), 3B-AP-21 (Develop software to solve problems)

## **Lesson Activity:**

### 1. **Introduction & Physical Activity: "Mystery Object Touch" (Time: 30 minutes)**
   - **Objective:** Appreciate physical features geniuses sense to identify objects.
   - Geniuses are blindfolded and handed various objects to feel and guess.
   - Discuss: Which clues helped? (Edges, shapes, textures) What was easy or tricky to identify?

### 2. **Code Along (60 min): "Edge Detectives"**
   - **Objective:** Detect and display edges and contours in an image using OpenCV.
   - **a) Load Image in Grayscale:**
     ```python
     import cv2
     img = cv2.imread("classroom_objects.jpg", 0)  # Load in grayscale
     cv2.imshow("Gray", img)
     cv2.waitKey(0)
     cv2.destroyAllWindows()
     ```
   - **b) Clean Up with Blur:**
     ```python
     blurred = cv2.GaussianBlur(img, (5,5), 0)
     ```
   - **c) Edge Detection (Canny):**
     ```python
     edges = cv2.Canny(blurred, 50, 200)
     cv2.imshow("Edges", edges)
     cv2.waitKey(0)
     cv2.destroyAllWindows()
     ```
     - *Experiment:* Change the lower/upper thresholds in `Canny()` and see what happens to the edges.
   - **d) Find and Draw Contours:**
     ```python
     contours, _ = cv2.findContours(edges, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
     out = cv2.cvtColor(img, cv2.COLOR_GRAY2BGR)
     cv2.drawContours(out, contours, -1, (0,255,0), 2)
     cv2.imshow("Contours", out)
     cv2.waitKey(0)
     cv2.destroyAllWindows()
     ```

### 3. **Guided Practice & Mini Project (45 min): Try on a New Photo**
   - **Objective:** Deepen hands-on contour work and experiment with new images.
   - Geniuses select a different classroom photo or their own cellphone snapshot.
   - Extensions:
     - Count the number of contours found (`len(contours)`).
     - Color the largest contour differently for emphasis.
     - Compare results by changing blur or Canny thresholds.

### 4. **Reflection & Sharing (15 min):**
   - **Objective:** Recognize challenges in mapping contours to “true objects.”
   - Geniuses share images and observations.
   - Discuss: When do contours/edges NOT match with real objects? (Think of fuzzy shadows, overlapping colors, soft vs. hard edges.)

## **Assessment:**
- Participation in the “mystery object” touch and discussion.
- Completion of the code-along and visualization of contours.
- Mini project: unique image with counted/colored contours.
- Engagement in group reflection and sharing.

## **Extra Activities:**
- Try with webcam feed for live edge detection.
- Experiment with different shapes (circles, rectangles) and see if the algorithm finds their contours.
- Compare Canny with other edge-detection methods (Sobel, Laplacian).

## **Reflection / Takeaways:**
- What worked well: The tactile activity brought shape/edge concepts to life; coding let geniuses visualize features computers "see."
- Improvements: Test with a variety of photos (some tricky, some simple); explain the effect of different edge thresholds or blurring.
- Next time: Lead toward using detected contours for more advanced analysis (shapes, tracking, or recognition).
