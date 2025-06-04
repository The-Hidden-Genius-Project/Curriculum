# Top-Down Shooter Extension: Environment Hazards and Objects

## Objectives

- **Placing Environmental Objects:** Geniuses will learn how to add static or animated obstacles and world-building objects into their game world.
- **Creating Hazard Zones:** Geniuses will design objects that respond to player collision by causing a consequence (such as destruction or damage).
- **Using Trigger Events:** Geniuses will implement Unity’s collision detection with trigger zones using `OnTriggerEnter()`.
- **Enhancing Level Design:** Geniuses will consider how obstacles and hazards affect strategy, difficulty, and flow in a top-down shooter.

## Overview

Geniuses will populate their top-down shooter with interactive environment hazards like spikes, lasers, or toxic puddles. These objects will trigger an effect—such as destroying the player—when touched. This lesson uses Unity’s Collider system, trigger zones, and player-object interactions, and supports the design of more tactical or intense gameplay. No UI or health bar is needed yet—just simple cause and effect using scripting and collision logic. These lessons may have overlap with lessons from the original Roll-A-Ball project - that is fine, repetition is great for memorization and practice. 

## Required Materials

- The **Roll‑A‑Ball** Unity project (completed from the previous unit).
- Familiarity with the Unity Editor, prefabs, and GameObject tags.
- Visual Studio (or your preferred code editor for Unity).

---

## Step-by-Step Instructions

### Part 1: Add Environment Objects

https://github.com/user-attachments/assets/b113fdf4-c768-456a-8707-e566f7672fc9

1. In the **Hierarchy**, right-click and go to **3D Object > Cube** or **Plane** to represent a hazard (e.g., a spike trap).
2. Rename the object to `"Hazard"` or something descriptive.
3. Resize and recolor the object using the **Scale tool** and a custom material (see previous material lesson if needed).
4. Make the object stand out from the ground or walls so the player knows it’s dangerous.
5. Add a **Box Collider** or **Mesh Collider** component. Make sure **"Is Trigger"** is checked.

---

### Part 2: Write Hazard Script

https://github.com/user-attachments/assets/1f16dcc6-7f4b-481b-8d90-a9e4c7dc9848

1. Create a new C# script named `"Hazard.cs"` and attach it to your hazard object.

2. Add the following code:

```csharp
using UnityEngine;

public class Hazard : MonoBehaviour
{
    void OnTriggerEnter(Collider other)
    {
        if (other.CompareTag("Player"))
        {
            Destroy(other.gameObject);
        }
    }
}
```

3. In the Unity Editor:

4. Select your Player GameObject.

5. In the Inspector, set the Tag dropdown to Player.

6. Make sure the Player object has a Collider and a Rigidbody (set Rigidbody to Kinematic if needed).

### Part 3: Turn Hazards into Prefabs

Once your hazard object has a material and a working script:

1. Drag the entire hazard object from the Hierarchy into your Prefabs folder in the Project window.

2. Now you can reuse it anywhere in your level.

3. Place multiple copies to create a challenge path or trap zone for the player.

### Part 4: Test and Expand

1. Press Play in Unity.

2. Move your player toward the hazard.

3. If they touch it, the player should disappear (be destroyed).

    i. If not: Double-check the Tag on the Player object.

4. Make sure the hazard’s collider is set to Trigger.

5. Confirm both objects have colliders.

6. Check for Console errors.

### Optional Expansion:

Create new scripts for hazards that move, reset the level, or play sound effects when triggered.

## Wrap-Up

- **Reflect:**  
Ask Geniuses how it felt to implement their first interactive hazard. Did it behave how they expected? Did the hazard affect the way they moved around the level?

- **Discussion:**
Why are hazards important in a top-down shooter?
What kind of emotions or decisions do hazards provoke in the player?
How can hazards help define the pace and shape of a level?
