# Top-Down Shooter Extension: Converting To A Bird's-Eye View or Top-Down View

## Objectives

 - **Refamiliarize:** Refresh your understanding of the Roll‑A‑Ball project’s structure and core mechanics.
 - **Convert Perspective:** Transition the game view from a third‑person, “follow‑cam” style to a top-down perspective.
 - **Code Mastery:** Deepen understanding of Unity by utlizing the Scene tools and properties.
 - **Design Flexibility:** Set the stage for further game extensions (e.g., adding shooting or more game modes).

## Overview

 In the original Roll‑A‑Ball project, the camera follows the player’s sphere from a fixed offset, giving a third‑person view. In this lesson, you’ll transform that viewpoint so that the player “sees” the world from the “top” of the game, as if we are looking down at the game.

## Required Materials

 - The **Roll‑A‑Ball** Unity project (completed from the previous unit).
 - Familiarity with the Unity Editor, C# basics, and the existing Ball Movement script.
 - The "Camera Controller" script from the Roll-A-Ball project. (Make sure the script is attached to your player and you have made no changes to it.)
 - Visual Studio (or your preferred code editor for Unity).

---

## Step-by-Step Instructions



### Method 1: 

 1. You can manually move your camera to look down at your game by holding right-click on the mouse while moving with WASD on the keyboard. Use Q to fly down, E to fly up.
    
 3. Continue from Step 4 in "Method 2" below to finish setting up your camera. 

### Method 2:

https://github.com/user-attachments/assets/35384d81-e932-450d-a96f-67d85a85127f

 1. In the Scene window, in the top-right corner, there are 3 dots. Click it and select “Overlay Menu”.
    
 2. In the pop-up window that appears, select “Orientation” and “Cameras”. This will bring up two items on your screen(if they are not already showing):
 a window that lets you see what the “Main Camera” game object is looking at, and a compass-like object we will call the "Scene Gizmo".
 
 3. Click the “Y” stick on the Scene Gizmo. Your Scene will flip to a top view of the game.
    
 4. In the hierarchy, right-click the “Main Camera” game object and select “Align with View” near the bottom of the list. This will convert the Main Camera to the current view of your Scene Camera (your view of the scene). Adjust the Main Camera view to your liking by using the Move tool (the hand icon in the tools bar).
    
 5. Test your game out (press the Play button at the top of the editor). As you move your player around, the camera will follow from above.

---

## Wrap-Up

- **Reflect:**  
  Ask your cohort what feelings the top-down view evokes compared to the third‑person perspective.

- **Discussion:**  
  How might a top-down view change the way the gameplay feels? What additional mechanics (such as aiming or interactive UI elements) could enhance the experience?

- **Next Steps:**  
  Use this as a refresher. Later lessons can build upon this base by extending mechanics (e.g., adding shooter components or dynamic camera transitions).
