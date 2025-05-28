# Modular Lesson: Lane-Based Movement for Endless Runner Games

## Overview
This lesson equips Geniuses with the tools to implement three-lane horizontal movement—perfect for Endless Runners like *Temple Run* or *Subway Surfers*. Players will switch lanes using left/right inputs, snapping to invisible lanes created in the Unity Editor using empty GameObjects.

## Objectives
By the end of this module, Geniuses will:
- Create lane position references in the scene using Transforms
- Track the current lane index and snap the player to lane positions
- Integrate lane switching into an existing movement system

## Key Terms

| Term        | Definition                                                                 |
|-------------|----------------------------------------------------------------------------|
| Lane Index  | Integer representing the current lane (e.g., -1, 0, 1 for L, C, R)         |
| Transform   | A component that stores position, rotation, and scale of a GameObject      |
| Snapping    | Instantly moving an object to a target position                            |
| Clamp       | A function to keep values within a minimum and maximum range               |

## Materials and Prep
- Unity project with working `PlayerController` (handles forward movement + jumping)
- Add an empty `GameObject` called `LanePositions` with 3 child `GameObjects`:
  - Name them `LeftLane`, `CenterLane`, `RightLane`
  - Position them in a straight line along the X-axis (e.g., -3, 0, +3)

> 🧠 Pro Tip: Parent the lane GameObjects under one object for easy reference and spacing

## Resources
- Unity Docs: [Transform Class](https://docs.unity3d.com/ScriptReference/Transform.html)
- Mathf.Clamp: https://docs.unity3d.com/ScriptReference/Mathf.Clamp.html

---

## Learning Activities

| Activity                | Description                                                          | Time |
|------------------------|----------------------------------------------------------------------|------|
| Scene Setup            | Create 3 lanes in the Unity Editor using empty GameObjects            | 10 min |
| Lane Script Breakdown  | Walk through how the lane logic works before implementation           | 5 min |
| Script Implementation  | Code and attach `LaneMovement.cs` to the player                       | 15 min |
| Player Testing         | Switch lanes using A/D or Left/Right Arrow keys                       | 10 min |
| Adjust & Customize     | Let students space lanes differently, add lane colors or markers      | 10 min |
| Wrap-Up Discussion     | Ask: “How could this change with more lanes, or curve-based lanes?”   | 5 min |

---

## New Script: `LaneMovement.cs`

### 📜 Add This Script to Player GameObject

```csharp
using UnityEngine;

public class LaneMovement : MonoBehaviour
{
    public Transform[] lanePositions; // Assign 3 lane GameObjects in the Inspector
    public float laneSwitchSpeed = 10f;

    private int currentLane = 1; // Start at center lane (index 1)
    private Vector3 targetPosition;

    void Start()
    {
        if (lanePositions.Length > 0)
        {
            targetPosition = lanePositions[currentLane].position;
        }
    }

    void Update()
    {
        if (Input.GetKeyDown(KeyCode.LeftArrow) || Input.GetKeyDown(KeyCode.A))
        {
            ChangeLane(-1);
        }
        else if (Input.GetKeyDown(KeyCode.RightArrow) || Input.GetKeyDown(KeyCode.D))
        {
            ChangeLane(1);
        }

        // Move the player to the target lane position
        Vector3 moveTo = new Vector3(
            targetPosition.x,
            transform.position.y,
            transform.position.z // Don’t move forward in this script
        );

        transform.position = Vector3.Lerp(transform.position, moveTo, Time.deltaTime * laneSwitchSpeed);
    }

    void ChangeLane(int direction)
    {
        int targetLane = Mathf.Clamp(currentLane + direction, 0, lanePositions.Length - 1);

        if (targetLane != currentLane)
        {
            currentLane = targetLane;
            targetPosition = lanePositions[currentLane].position;
        }
    }
}
```

---

## Key Considerations
- Make sure Geniuses assign all 3 lanes in the Unity Inspector or they'll get null reference errors.
- Vector3.Lerp() smooths the lane movement for a satisfying “slide.” You can use transform.position = moveTo for instant snap instead.
- This script doesn’t handle forward movement or jumping—PlayerController.cs should continue to manage that.
- You can expand the system later with:
    - Lane obstacles
    - Slow/fatigue lanes
    - Dynamic lane creation during runtime

## Optional Extensions
- Create visible paths or colored trails under each lane to make switching more intuitive.
- Add animations or sound effects to reinforce lane change feedback.
- Increase to 5 lanes by spacing more GameObjects and adjusting currentLane.