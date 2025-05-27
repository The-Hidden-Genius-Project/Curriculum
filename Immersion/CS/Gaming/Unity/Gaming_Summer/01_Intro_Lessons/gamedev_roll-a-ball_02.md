# Lesson Plan 2: Dynamic Cameras & Collectibles – Player Interaction Refined

## Overview
This lesson builds on the foundation set in Lesson 1 by diving deeper into the Camera Controller script and introducing collectibles. Geniuses will sharpen their understanding of Unity’s physics and collision systems and begin shaping interactive elements of their projects, building toward genre customization.

## Objectives
By the end of this session, Geniuses will:
- Understand and modify a Camera Controller script to follow the player dynamically.
- Implement collectible items using Unity tags and OnTriggerEnter methods.
- Practice debugging and scene testing for real-time player interaction.

## Key Terms

| Term             | Definition                                                                 |
|------------------|----------------------------------------------------------------------------|
| Follow Camera    | A camera that tracks the player’s movement from a fixed or relative position. |
| OnTriggerEnter   | A Unity event function that detects when another collider enters a trigger collider. |
| Tag              | A label assigned to GameObjects for organizational or scripting purposes.   |
| Collision        | An event where two physics objects interact within the Unity physics engine.|
| Trigger Collider | A collider that detects overlaps without physical collisions.               |

## Materials and Prep
- Unity project from Lesson 1 loaded and functional
- Camera Follow Script template (optional handout or pasted from tutorial)
- Geniuses’ notebooks or digital note space for script reflection
- Visual diagram of Camera Follow flow (optional for visual learners)

## Resources
- [Unity Learn – Roll-a-Ball](https://learn.unity.com/project/roll-a-ball)
- [Unity Docs – OnTriggerEnter](https://docs.unity3d.com/ScriptReference/Collider.OnTriggerEnter.html)
- [Unity Docs – Camera](https://docs.unity3d.com/Manual/class-Camera.html)

## Learning Activities (Total Time: 55 minutes)

| Activity                   | Description                                                                 | Time |
|---------------------------|-----------------------------------------------------------------------------|------|
| Welcome & Objectives Recap| Remind students of prior scene setup. Share today's goal: motion + collection. | 5 min |
| Guided Scripting – Camera | Review and edit the camera follow script. Explain each line.                 | 15 min |
| Add Collectible Objects   | Create new sphere GameObjects as collectibles. Assign tag “PickUp”.          | 10 min |
| Script Collect Behavior   | Implement `OnTriggerEnter()` to detect and remove collectibles.              | 15 min |
| Playtest & Debug          | Let Geniuses test collisions and camera behavior. Encourage tinkering.       | 5 min |
| Exit Ticket               | Ask: “What’s one thing the camera should do in your genre game?”             | 5 min |

## Core Scripts (C#)

### 🎥 CameraController.cs

```csharp
using UnityEngine;

public class CameraController : MonoBehaviour
{
    public GameObject player;
    private Vector3 offset;

    void Start()
    {
        offset = transform.position - player.transform.position;
    }

    void LateUpdate()
    {
        transform.position = player.transform.position + offset;
    }
}
```

## 🌀 Pickup.cs Script (Basic Trigger)
```csharp
using UnityEngine;

public class PickUp : MonoBehaviour
{
    void OnTriggerEnter(Collider other)
    {
        if (other.CompareTag("Player"))
        {
            gameObject.SetActive(false);
        }
    }
}
```
---
## Key Considerations
- Walk through the vector math in the camera offset script — this builds intuition for future 3D design.
- Ensure Geniuses understand the difference between physical collisions and triggers.
- Promote experimenting with collectible object shape, size, and materials for fun and ownership.
- Peer-review the tag naming and script application — prevent runtime bugs before they hit Play.
- Let camera follow behavior spark genre-specific ideas (e.g., horror over-the-shoulder, top-down RPG, racing cam).