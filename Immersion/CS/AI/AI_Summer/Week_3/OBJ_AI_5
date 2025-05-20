<img src="https://github.com/Hgp-GeniusLabs/Curriculum/blob/10734f2c827128dde773ea4f266d154d46977866/Org-Wide/Assets/hgp_logo_original.png" width="150"/>

# Lesson Plan: Modern Deep Learning—Using YOLOv8

## **Duration:**
2.5 hours (150 minutes)

## **Lesson Overview:**
This lesson introduces geniuses to modern, deep learning-based object detection using YOLOv8. Through a fast-paced group game and practical coding, geniuses will see how advanced AI models quickly and accurately identify objects in images, and then apply YOLO on their own photos.

## **Objectives:**
- Understand the basics of deep learning object detection.
- Use YOLOv8 to detect multiple objects in a single image.
- Access and interpret object detection results, including bounding boxes and confidence scores.
- Recognize YOLO’s strengths and typical errors.

## **Materials:**
- Computers with Python and Ultralytics YOLOv8 installed (`pip install ultralytics`)
- Sample photos: `classroom_objects.jpg`, plus individual desk/table images
- Projector or display for results sharing
- Two very similar images for "Spot the Odd One" activity

## **Standards:**
- ISTE Standards: Computational Thinker, Innovative Designer
- CSTA Standards: 2-AP-13 (Use libraries), 3B-AP-21 (Develop software to solve problems)

## **Lesson Activity:**

### 1. **Introduction & Physical Activity: "Spot the Odd One" (Time: 30 minutes)**
   - **Objective:** Illustrate the need for fast, accurate vision—like YOLO!
   - Flash two nearly identical images to the class for a few seconds each.
   - Geniuses compete to spot and list all the minor differences—simulating the "You Only Look Once" principle of speed and attention to detail.
   - **Debrief:** What was missed in a quick glance? What helped you spot changes? How might a machine do better or worse?

### 2. **Code Along (60 min): "YOLO with Ultralytics"**
   - **Objective:** Run deep learning object detection on real images using YOLOv8.
   - **a) Install & Import:**
     ```python
     # In terminal/cmd:
     pip install ultralytics
     # In code:
     from ultralytics import YOLO
     model = YOLO('yolov8n.pt')
     ```
   - **b) Predict on an Uploaded Image:**
     ```python
     results = model('classroom_objects.jpg')
     results.show()  # Opens a new window with boxes drawn
     ```
   - **c) Access Detections Programmatically:**
     ```python
     for r in results:
         for box in r.boxes:
             print(box.xyxy, box.conf, box.cls)
     ```
   - Walk through interpreting each element (box coordinates, confidence score, class).

### 3. **Guided Practice & Mini Project (45 min): Try YOLO On Your Own Image**
   - **Objective:** Experience real-world object detection and results analysis.
   - Geniuses take or upload a photo of their desk or table.
   - Run YOLOv8 on their image and record all detected objects & corresponding confidence scores.
   - List or present all detections; compare with what’s really present.

### 4. **Reflection & Sharing (15 min):**
   - **Objective:** Critically evaluate model results and discuss limitations.
   - Discuss: What can YOLO do that classic detectors cannot? What objects did it detect (or miss)? Which detections were wrong, and how confident was YOLO in its answers?
   - Share notable examples, including any amusing model mistakes!

## **Assessment:**
- Participation in the "Spot the Odd One" activity and discussion.
- Successful YOLO execution: objects detected in at least one image.
- Mini project: list of detected objects/confidence scores from the genius's own photo.
- Group reflection and thoughtful discussion of YOLO outputs.

## **Extra Activities:**
- Try YOLO on outdoor photos, group photos, or online images.
- Experiment with different YOLO model sizes (e.g., `yolov8s.pt`, `yolov8m.pt`) for speed/accuracy tradeoffs.
- Plot detected object bounding boxes with matplotlib or save results as images.

## **Reflection / Takeaways:**
- What worked well: Quick vision game highlighted real speed/attention challenges; YOLO code made high-tech detection accessible.
- Improvements: Ensure all geniuses have sample images; allow more time for large model downloads.
- Next time: Investigate custom model training or using YOLO for real-time webcam detection.
