# Computer Vision: Images as Data, Object Detection, and Bounding Boxes

**Section:** Summer Week 3: Vision AI & Sports Analytics

Learn how AI systems see — from image classification to detecting and locating multiple objects in a scene.

- **Difficulty:** intermediate
- **Estimated time:** 70 min
- **Labs lesson id:** `ais-computer-vision-and-object-detection`

---

## What Can AI See?

Humans look at images and instantly understand a lot. AI systems have to process that same world through **data, patterns, and models**.

**Computer vision** is the branch of AI that helps systems interpret and reason about images and video — identifying, detecting, tracking, and analyzing visual information.

The big idea: **images are data**. To you, an image feels like a scene. To a computer, it's pixels — and vision systems learn patterns across colors, shapes, edges, textures, and spatial relationships.

Where vision AI matters: accessibility tools, sports analytics, object recognition, quality control, security systems, navigation and transportation, retail and inventory, media tools.

## The Vision System Behaviors

- **Image classification** — one main decision about the whole image ("this image contains a basketball court")
- **Object detection** — find and label *multiple* objects within the image ("player here, ball here, hoop here")
- **Tracking** — follow objects across time
- **Scene understanding, segmentation, event recognition** — deeper interpretations

### Classification vs Detection

Which does each scenario need?

- Decide whether an image contains a basketball court → *classification*
- Find every player and the ball in a game photo → *detection*
- Decide whether a photo is indoor or outdoor → *classification*
- Find all traffic signs in a street image → *detection*

Classification gives one label for the image. Detection gives multiple labels **plus locations**.

## Bounding Boxes

A **bounding box** is a rectangle around a detected object — the simplest and most common way to represent *where* an object is. An object detection system outputs, per object: a **label**, a **location** (bounding box), and often a **confidence score**.

## Why Vision Is Hard

Lighting changes · angle changes · blur · crowding · **occlusion** (objects blocking each other) · motion · small objects · low-quality input · biased or incomplete training data.

And errors come in two flavors:

- **False positive** — the system thinks something is there when it is not
- **False negative** — the system misses something that is there

Confidence does not always equal correctness.

## Code-Along: Vision System Planner

```python
# vision_system_planner.py
# Design a computer vision system concept.

print("Welcome to the Vision System Planner\n")

app_name = input("What is the name of your vision AI app? ")
visual_input = input("What visual input does it use? ")
task_type = input("What task does the system perform? (classification, detection, tracking, scene understanding, etc.) ")
output_type = input("What output does the system produce? ")
trust_concern = input("What is one trust or ethics concern? ")

print("\n--- Vision AI System Summary ---")
print(f"App Name: {app_name}")
print(f"Visual Input: {visual_input}")
print(f"Task Type: {task_type}")
print(f"Output Type: {output_type}")
print(f"Trust Concern: {trust_concern}")

print("\n--- Reflection ---")
print("What makes this a vision system?")
print("Why is visual input important here?")
print("What should a user still verify before trusting the output?")
```

## Code-Along: Object Detection Planner

```python
# object_detection_planner.py
# Plan an object detection system.

print("Welcome to the Object Detection Planner\n")

system_name = input("What is the name of your object detection system? ")
scene_type = input("What kind of scene does the system analyze? ")
objects_to_detect = input("What objects should the system detect? ")
why_detection_matters = input("Why does detection matter in this use case? ")
risk = input("What could go wrong if the system misses or mislabels an object? ")

print("\n--- Object Detection System Summary ---")
print(f"System Name: {system_name}")
print(f"Scene Type: {scene_type}")
print(f"Objects to Detect: {objects_to_detect}")
print(f"Why Detection Matters: {why_detection_matters}")
print(f"Risk: {risk}")

print("\n--- Reflection ---")
print("Would this scene have one object or many?")
print("Would objects overlap or move quickly?")
print("Would human review still be needed?")
```

### How Detection Output Is Structured

This is how a real system might represent detected objects — label, bounding box coordinates, confidence:

```python
# optional_detected_objects.py
detected_objects = [
    {"label": "player", "location": "(120, 80, 200, 260)", "confidence": 0.93},
    {"label": "basketball", "location": "(310, 140, 340, 170)", "confidence": 0.81},
    {"label": "hoop", "location": "(500, 60, 560, 140)", "confidence": 0.88}
]

print("\n--- Example Detection Output ---")
for obj in detected_objects:
    print(f"Label: {obj['label']}")
    print(f"Bounding Box: {obj['location']}")
    print(f"Confidence: {obj['confidence']}\n")
```

## Responsible Vision AI

Ask: who is affected by mistakes? Think about fairness in recognition, privacy and surveillance concerns, and when human review is necessary. Be careful with public-facing claims — a system that watches people carries real responsibility.

## Your Turn: Design a Vision AI Concept

Create `my_vision_system.py` or `my_object_detector.py` — a vision-based software concept (sports shot tracker, smart inventory scanner, scene description helper, retail shelf monitor, training form analyzer...). Include:

- system name · visual input type · task type (classification / detection / tracking) · output type
- one product use case
- one trust or ethics concern
- one responsible design choice

Ask yourself: Is it classifying the whole image or finding things within it? What makes this scene messy or difficult? What happens if a critical object is missed?

## Check Yourself

1. What is computer vision?
2. What is one difference between image classification and object detection?
3. What is a bounding box, and what does a detection system typically output alongside it?

## Knowledge check

1. To an AI system, what is an image?
   - [ ] A feeling
   - [x] Data made of pixels with learnable patterns
   - [ ] A file that cannot be processed
   - [ ] Always a perfect representation of reality
   > Images are data — vision systems learn patterns across colors, shapes, edges, textures, and spatial relationships.

2. Which task requires object detection rather than image classification?
   - [ ] Deciding whether a photo is indoor or outdoor
   - [ ] Deciding whether an image contains a basketball court
   - [x] Finding every player and the ball in a game photo
   - [ ] Labeling an image as a cat picture
   > Detection finds and locates multiple objects within a scene; classification gives one label for the whole image.

3. What is a false negative in an object detection system?
   - [ ] The system detects something that is not there
   - [x] The system misses something that is really there
   - [ ] The system runs out of memory
   - [ ] The system outputs a negative number
   > A false negative is a missed detection; a false positive is detecting something that is not actually present.

4. What does a bounding box represent?
   - [ ] The confidence of the model
   - [x] The rectangle marking where a detected object is located in the image
   - [ ] The image resolution
   - [ ] The training data size
   > A bounding box is a rectangle around a detected object — the common way detection systems represent object location.

