import cv2               # For camera access and drawing
from ultralytics import YOLO   # For using pre-trained object detection models
import random            # For random color generation (optional)

# Load the YOLOv8 pre-trained model (works out of the box with many objects!)
model = YOLO('yolov8n.pt')  # 'n' = nano, runs fast on most laptops

# These are the object names YOLO can detect by default
# Let's allow students to choose objects to detect and their names/colors:
COCO_CLASSES = model.names

# --- STUDENT CUSTOMIZATION ---

# List of object names to detect - students can change these!
my_objects = ['person', 'cat', 'dog', 'cell phone']  # << Edit this list!

# Custom display names (optional)
custom_names = {
    'person': 'Human',
    'cat': 'Kitty',
    'dog': 'Pupper',
    'cell phone':'Iphone'
}

# Draw box color per class - students can edit RGB values ([R,G,B] 0-255)
box_colors = {
    'person': [0, 255, 0],      # Green box
    'cat': [255, 0, 0],         # Blue box
    'dog': [0, 0, 255],   
    'cell phone': [0, 0, 255],     # Red box
}

# Open webcam (device 0 is the default camera; change to 1 if using another camera)
cap = cv2.VideoCapture(0)

# Make sure webcam starts correctly
if not cap.isOpened():
    print("Error: Could not open webcam.")
    exit()

while True:
    ret, frame = cap.read()
    if not ret:
        print("Failed to capture frame")
        break

    # Use YOLO to detect objects in the frame
    results = model.predict(frame, conf=0.5)  # conf=0.5 is confidence threshold

    # Loop over detected boxes in predictions
    for result in results:
        # Each 'result.boxes.cls' gives predicted class indices
        for box, cls_id in zip(result.boxes.xyxy, result.boxes.cls):
            class_name = COCO_CLASSES[int(cls_id)]

            # Only draw if it's in the list to detect
            if class_name in my_objects:
                # Extract box coordinates (x1, y1, x2, y2)
                x1, y1, x2, y2 = map(int, box)

                # Get color for the box (or random if not specified)
                color = box_colors.get(class_name, [random.randint(0,255) for _ in range(3)])
                
                # Draw rectangle box
                cv2.rectangle(frame, (x1, y1), (x2, y2), color, 2)

                # Choose label: custom name or object class name
                label = custom_names.get(class_name, class_name).capitalize()
                
                # Draw label
                cv2.putText(frame, label, (x1, y1 - 10),
                            cv2.FONT_HERSHEY_SIMPLEX, 0.9,
                            color, 2)
    
    cv2.imshow("Live Object Detection - Press 'q' to Quit", frame)

    # Exit when user presses 'q'
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

# Release camera and close windows
cap.release()
cv2.destroyAllWindows()
