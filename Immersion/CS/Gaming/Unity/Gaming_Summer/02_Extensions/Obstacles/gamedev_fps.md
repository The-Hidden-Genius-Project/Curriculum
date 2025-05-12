# 🎮 Lesson Plan: Converting To A First-Person Game

## Objectives

- **Refamiliarize:** Refresh your understanding of the Roll‑A‑Ball project’s structure and core mechanics.
- **Convert Perspective:** Transition the game view from a third‑person, “follow‑cam” style to a first‑person perspective.
- **Code Mastery:** Deepen understanding of C# scripting by implementing camera control and integrating mouse look.
- **Design Flexibility:** Set the stage for further game extensions (e.g., adding shooting or more game modes).

## Overview

In the original Roll‑A‑Ball project, the camera follows the player’s sphere from a fixed offset, giving a third‑person view. In this lesson, you’ll transform that viewpoint so that the player “sees” the world from the ball’s perspective—just like in most first‑person games. You’ll need to modify the camera position, create a mouse look script, and adjust the player’s movement to maintain fluid control.

## Required Materials

- The **Roll‑A‑Ball** Unity project (completed from the previous unit).
- Familiarity with the Unity Editor, C# basics, and the existing Ball Movement script.
- Visual Studio (or your preferred code editor for Unity).

---

## Step-by-Step Instructions

### 1. Preparation and Project Backup

- **Backup Your Project:** Before making changes, duplicate your current Roll‑A‑Ball project so you can always revert to the original third‑person version if needed.
- **Open the Project:** Launch your Unity project and confirm that the scene is running as expected in the original setup.

### 2. Reconfiguring the Camera for First-Person View

#### A. Detach the Camera from the Ball

- In the current scene hierarchy, select the **Main Camera**.
- If the camera is a child of the Ball (or a follow‑cam script is in use), remove or disconnect it.  
  > *Tip:* Drag the camera out of the Ball’s hierarchy so that you can reposition it manually.

#### B. Create a “Head” GameObject

- Create an empty GameObject as a child of the Ball that will act as the “head” position:
  1. Right‑click on the Ball in the Hierarchy.
  2. Select **Create Empty**.
  3. Rename it to `HeadPosition`.
  4. Set its local position to approximately `(0, 0.5, 0)`—this places the camera at eye‑level.
- Now, drag the **Main Camera** to be a child of `HeadPosition`.

#### C. Adjust the Main Camera Settings

- Select the Main Camera and set its **Transform** local position and rotation as needed:
  - **Local Position:** Should remain at `(0, 0, 0)` relative to `HeadPosition`.
  - **Rotation:** Initially set to `(0, 0, 0)` so the camera looks forward from the head.
- Optionally, disable any previous camera-follow scripts that may conflict with our first‑person behavior.

### 3. Implementing Mouse Look for a First-Person Experience

We’ll now write a script that uses mouse input to control where the player looks. This “mouse look” script will be attached to the Main Camera so that it rotates vertically (pitch) while horizontal rotation is applied to the parent “HeadPosition” or directly to the Ball.

#### A. Creating the MouseLook Script

1. **Create a Script:**
   - In the Project pane, create a new C# script called `MouseLook.cs` (inside your **Scripts** folder).

2. **Populate the Script:**

Below is the detailed code snippet with inline comments:

```csharp
using UnityEngine;

public class MouseLook : MonoBehaviour
{
    // Sensitivity factor for mouse input
    public float mouseSensitivity = 100f;

    // Reference to the parent object that will handle horizontal rotation (typically the Ball or HeadPosition’s parent)
    public Transform playerBody;

    // Internal rotation state for vertical (pitch) rotation
    private float xRotation = 0f;

    void Start()
    {
        // Lock the cursor to the game screen
        Cursor.lockState = CursorLockMode.Locked;
    }

    void Update()
    {
        // Get mouse movement inputs
        float mouseX = Input.GetAxis("Mouse X") * mouseSensitivity * Time.deltaTime;
        float mouseY = Input.GetAxis("Mouse Y") * mouseSensitivity * Time.deltaTime;

        // Adjust the vertical rotation – subtract so moving the mouse upward looks up
        xRotation -= mouseY;

        // Clamp the vertical rotation to avoid flipping (looking too far up or down)
        xRotation = Mathf.Clamp(xRotation, -90f, 90f);

        // Apply the vertical rotation to the camera (local rotation)
        transform.localRotation = Quaternion.Euler(xRotation, 0f, 0f);

        // Apply horizontal rotation to the player body (or Ball)
        if (playerBody != null)
        {
            playerBody.Rotate(Vector3.up * mouseX);
        }
    }
}
```
#### B. Attach and Configure the `MouseLook` Script

- **Attach the Script:**
  - Select the **Main Camera** (which is now under `HeadPosition`).
  - Drag the `MouseLook.cs` script onto the camera GameObject.

- **Assign the Player Body:**
  - In the Inspector for the `MouseLook` component, drag your Ball (or its parent GameObject) into the `Player Body` slot.

- **Test the Camera:**
  - Hit **Play** in Unity.
  - You should see that moving the mouse rotates the camera **vertically** and the player (Ball) **horizontally**.

---

### 4. Tweaking Player Movement for a First-Person Controller

While the original **Roll-A-Ball** script uses physics (via `AddForce`) for movement, you may notice that in first-person mode, the rotation of the Ball does not necessarily correlate with the camera’s direction. 

To deliver a true first-person feel, you might want to refine how the Ball moves based on its **forward-facing direction**.

---

#### A. Modify the Movement Script (Optional)

If you'd like the Ball's movement to follow the camera’s forward vector, consider updating the movement script as follows:

```csharp
using UnityEngine;

public class FirstPersonController : MonoBehaviour
{
    public float speed = 25f;
    private Rigidbody rb;
    // A reference to the HeadPosition or Camera if you wish to align movement with its forward vector
    public Transform cameraTransform;

    void Start()
    {
        rb = GetComponent<Rigidbody>();
        if (cameraTransform == null)
        {
            // Optionally find the Main Camera if not set
            cameraTransform = Camera.main.transform;
        }
    }

    void FixedUpdate()
    {
        // Capture input axes
        float moveHorizontal = Input.GetAxis("Horizontal");
        float moveVertical = Input.GetAxis("Vertical");

        // Use camera’s forward and right vectors to calculate movement direction
        Vector3 forward = cameraTransform.forward;
        Vector3 right = cameraTransform.right;

        // Project the vectors on the horizontal plane (y = 0)
        forward.y = 0f;
        right.y = 0f;
        forward.Normalize();
        right.Normalize();

        // Calculate the move direction
        Vector3 move = (right * moveHorizontal + forward * moveVertical).normalized;

        // Apply force for movement
        rb.AddForce(move * speed);
    }
}
```

### 4B. Attach the Script and Set References

- **Attach this Script:**
  - Replace or supplement your existing Ball movement script with this one (making sure the class name and file name match).

- **Set the Camera Reference:**
  - In the Inspector, assign the Main Camera (or `HeadPosition`) to the `cameraTransform` field.

---

### 5. Testing and Debugging

- **Play Mode Testing:**  
  Launch Play Mode and test that:
  - The camera rotates as you move the mouse.
  - The ball moves in the direction the camera is facing.

- **Fine-Tuning:**  
  Adjust the `mouseSensitivity` and `speed` variables in the Inspector to fine‑tune the experience.

- **Troubleshooting Tips:**
  - If the camera’s rotation seems off, double‑check the Parent assignments.
  - Ensure the cursor is locked (you may see a locked cursor icon during Play Mode).

---

## Wrap-Up

- **Reflect:**  
  Ask your cohort what feelings the first‑person view evokes compared to the third‑person perspective.

- **Discussion:**  
  How might a first‑person view change the way the gameplay feels? What additional mechanics (such as aiming or interactive UI elements) could enhance the experience?

- **Next Steps:**  
  Use this as a refresher. Later lessons can build upon this base by extending mechanics (e.g., adding shooter components or dynamic camera transitions).