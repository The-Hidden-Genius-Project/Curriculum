# 🎥 Endless Runner-Style CameraController

## Overview
In this lesson, Geniuses will separate camera movement logic from the PlayerController and build a **dedicated follow camera** suited for forward-moving, lane-based gameplay. This camera will track the player’s position smoothly, anticipate jumps and obstacles, and provide a dynamic view of the terrain ahead.

## Objectives
- Upgrade the Roll-A-Ball default `CameraController` script so that it follows the player with a forward-focused offset.
- Maintain smooth transitions and vertical tracking for jumping.
- Support a clear line of sight for incoming obstacles and pickups.

## Key Terms
| Term | Definition |
|------|------------|
| **Offset** | The spatial difference between the camera and the player GameObject. |
| **Lerp** | Linear Interpolation — a way to smoothly transition values over time. |
| **FixedUpdate** | A Unity lifecycle method used for consistent timing with physics-based movement. |
| **Transform.LookAt()** | Rotates the camera to continuously look at a target GameObject. |

## Materials and Prep
- Unity Editor (any version 6+)
- An existing Endless Runner scene with PlayerController and terrain system
- Player GameObject with `Rigidbody`
- Camera set to `MainCamera` tag

## Resources
- [Unity Docs: Transform.LookAt](https://docs.unity3d.com/ScriptReference/Transform.LookAt.html)
- [Mathf.Lerp](https://docs.unity3d.com/ScriptReference/Mathf.Lerp.html)
- Roll-A-Ball Endless Terrain Setup

---

## 💻 CameraController.cs – The Script

```csharp
// CameraController.cs
using UnityEngine;

public class CameraController : MonoBehaviour
{
    public Transform player; // The player to follow
    public Vector3 offset = new Vector3(0f, 5f, -10f); // Camera position relative to the player
    public float smoothSpeed = 5f;

    void LateUpdate()
    {
        if (player == null) return;

        Vector3 targetPosition = player.position + offset;

        // Smoothly interpolate between current and target position
        transform.position = Vector3.Lerp(transform.position, targetPosition, smoothSpeed * Time.deltaTime);

        // Optional: Keep the camera looking slightly ahead or down at the player
        transform.LookAt(player.position + Vector3.forward * 5f);
    }
}
```

---

## 🧪 Learning Activities & Time (25–30 mins)

### Activity 1: Setup (5 mins)
- Create an empty GameObject named Main Camera Rig
- Move the Main Camera under this object
- Reset Main Camera's transform
- Position Main Camera Rig using offset: Y: 5, Z: -10

### Activity 2: Script Implementation (10 mins)
- Create and assign CameraController.cs to the Main Camera
- Drag the Player GameObject into the player field in the Inspector
- Adjust the offset and smooth speed as desired

### Activity 3: Test and Tune (10–15 mins)
- Enter Play Mode
- Adjust the offset to see more of the upcoming terrain
- Increase smoothSpeed to make camera feel more responsive
- Optionally adjust LookAt to lean the camera forward

## 🔍 Key Considerations
- Avoid a static camera for endless runners — it must follow the action fluidly.
- Make sure the camera doesn’t shake or clip into terrain when jumping.
- Offset should balance vertical tracking (for jumps) and forward vision (for obstacles).
- Use LateUpdate() instead of Update() to ensure camera moves after the player has updated their position.

## 🧠 Bonus Challenge
- Try adding a small bounce or spring effect when the player jumps using Mathf.Sin() and time.
- Or allow the camera to shift left/right very slightly when changing lanes — just enough to create subtle feedback