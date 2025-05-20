<img src="https://github.com/Hgp-GeniusLabs/Curriculum/blob/10734f2c827128dde773ea4f266d154d46977866/Org-Wide/Assets/hgp_logo_original.png" width="150"/>

# Lesson Plan: Real-Time Object Detection with Webcam

## **Duration:**
2.5 hours (150 minutes)

## **Lesson Overview:**
In this lesson, geniuses will learn how to apply object detection to live video streams from a webcam. Geniuses will measure frame rates, observe detection speed, and experience the difference between still image and real-time detection, both through hands-on activity and practical coding.

## **Objectives:**
- Run object detection in real time using a webcam.
- Measure and discuss live detection performance (speed, accuracy).
- Experiment with live scenes, objects, and movement effects on detection.
- Understand practical factors that affect real-time AI deployment.

## **Materials:**
- Computers with webcam, Python, OpenCV, and Ultralytics YOLOv8 installed
- Projector/screen for demo and sharing
- Classroom with diverse and movable objects

## **Standards:**
- ISTE Standards: Computational Thinker, Innovative Designer
- CSTA Standards: 2-AP-13 (Use libraries), 3B-AP-21 (Develop software to solve problems)

## **Lesson Activity:**

### 1. **Introduction & Physical Activity: "Speed Labeling Race" (Time: 30 minutes)**
   - **Objective:** Relate observation and detection speed to real-time object detection.
   - In small groups, geniuses have 60 seconds to spot and write down as many unique objects in the classroom as possible.
   - Count and share results. Discuss: What was missed in a rush? How did movement/distraction affect you?

### 2. **Code Along (60 min): "Live YOLO Webcam"**
   - **Objective:** Run live YOLO object detection with real-time video input.
   - Walk through this code to launch real-time detection:
     ```python
     import cv2
     from ultralytics import YOLO

     model = YOLO('yolov8n.pt')
     cap = cv2.VideoCapture(0)

     while True:
         ret, frame = cap.read()
         results = model(frame)
         annotated = results[0].plot()
         cv2.imshow('YOLO Webcam', annotated)
         if cv2.waitKey(1) & 0xFF == ord('q'):
             break

     cap.release()
     cv2.destroyAllWindows()
     ```
   - Troubleshoot if the webcam fails to load, or if FPS is low.

### 3. **Guided Practice & Mini Project (45 min): Live Object Counting Challenge**
   - **Objective:** Explore live detection variabilities and observe effects of new/moving objects.
   - Geniuses count the number of objects YOLO detects live in the room.
   - Experiment: Move, add, or remove objects and see if and how the detections respond in real time.
   - Optional: Try to measure or print FPS for real performance feedback.

### 4. **Reflection & Sharing (15 min):**
   - **Objective:** Discuss the realities and challenges of live object detection.
   - How is real-time detection different from analyzing still images? What factors influence speed/accuracy? (Lighting, object movement, video resolution, computer speed)
   - Share experiences and any surprises about detection quality or response.

## **Assessment:**
- Participation in the speed-labeling race and group discussion.
- Successful execution of real-time YOLO webcam detection.
- Mini project: live demonstration and analysis of detected objects and performance.
- Reflection and engagement in sharing session.

## **Extra Activities:**
- Try different model sizes (e.g., `yolov8s.pt`) and measure FPS on your computer.
- Implement basic FPS/performance tracking and display on the video frame.
- Attempt detection in different environments (outdoors, hallway, etc.).

## **Reflection / Takeaways:**
- What worked well: The "race" got geniuses observing quickly; live detection with YOLO is motivating and interactive.
- Improvements: Prepare backup laptops/webcams; walk through FPS troubleshooting for slow hardware.
- Next time: Use YOLO for tracking moving objects, or try running on mobile devices for comparison.
