# Top-Down Shooter Extension: Environment Hazards and Objects

## Objectives

- **Placing Environmental Objects:** Geniuses will learn how to add static or animated obstacles and world-building objects into their game world.
- **Creating Hazard Zones:** Geniuses will design objects that respond to player collision by causing a consequence (such as destruction or damage).
- **Using Trigger Events:** Geniuses will implement Unity’s collision detection with trigger zones using `OnTriggerEnter()`.
- **Enhancing Level Design:** Geniuses will consider how obstacles and hazards affect strategy, difficulty, and flow in a top-down shooter.

## Overview

Geniuses will populate their top-down shooter with interactive environment hazards. These objects will trigger an effect—such as destroying the player—when touched. This lesson uses Unity’s Collider system, trigger zones, and player-object interactions, and supports the design of more tactical or intense gameplay. No UI or health bar is needed yet—just simple cause and effect using scripting and collision logic. These lessons may have overlap with lessons from the original Roll-A-Ball project. That is fine, repetition is great for memorization and practice. 

## Prerequisites

- The **Roll‑A‑Ball** Unity project (completed from the previous unit).
- Familiarity with the Unity Editor, prefabs, and GameObject tags, and importing assets.
- Visual Studio (or your preferred code editor for Unity).
- A Prefabs folder in the Project section

---

## Step-by-Step Instructions

### Part 1: Add Environment Objects

https://github.com/user-attachments/assets/b113fdf4-c768-456a-8707-e566f7672fc9

1. In the **Hierarchy**, right-click and go to **3D Object > Cube** or **Plane** to represent a hazard (e.g., a spike trap).
2. Rename the object to `"Hazard"` or something descriptive.
3. Resize and recolor the object using the **Scale tool** and a custom material (see previous material lesson if needed).
4. Make the object stand out from the ground or walls so the player knows it’s dangerous.
5. Add a **Box Collider** component and make sure **"Is Trigger"** is checked.
6. Drag your object from the hierarchy into the Prefabs folder. If a window pops up, press "Original Prefab".

---

### Part 2: Write Hazard Script

https://github.com/user-attachments/assets/1f16dcc6-7f4b-481b-8d90-a9e4c7dc9848

1. Create a new C# script named `"Hazard"`.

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

5. In the Inspector, set the "Tag" dropdown to `Player`.

6. Make sure the Player GameObject has a "Collider" and a "Rigidbody" component.

### Part 3: Turn Hazards into Prefabs

Once your hazard object has a material and a working script:

1. Drag the entire hazard object from the Hierarchy into your Prefabs folder in the Project window.

2. Now you can reuse it anywhere in your level.

3. Place multiple copies to create a challenge path or trap zone for the player.

### Part 4: Test

1. Press Play in Unity.

2. Move your player toward the hazard.

3. If they touch it, the player should disappear (be destroyed).

    i. If not: Double-check the Tag on the Player object.

4. Make sure the hazard’s collider isTrigger is checked.

5. Confirm both GameObjects have colliders.

6. Check for Console errors.

### Part 5: (Optional) Creating a Disappearing Trap

https://github.com/user-attachments/assets/d27bbda7-7728-4c0a-82c7-29f88b6e40e2

1. Download this VFX asset, or choose another VFX: https://assetstore.unity.com/packages/vfx/particles/vfx-magical-flames-293962
2. Import VFX asset into your Unity project.
4. Create an empty GameObject → name it `FlameTrap`.
5. Add a "Box Collider" and set isTrigger to `true` (check the box). Adjust the Collider to fit the effect by clicking "Edit Collider". Make sure this covers the effect completely. 
6. Create a new script named `FlameTrap.cs` and assign the following code:
```csharp
   using UnityEngine;
   using System.Collections;

    public class FlameTrap : MonoBehaviour
    {
    public float damagePerSecond;
    public float activeDuration;
    public float inactiveDuration;

    public GameObject visualEffect; // Assign the flame-only child object

    private bool isActive = false;

    private void Start()
    {
        StartCoroutine(FlameCycle());
    }

    IEnumerator FlameCycle()
    {
        while (true)
        {
            
            isActive = true;
            SetTrapVisual(true);
            yield return new WaitForSeconds(activeDuration); //turn on the flame for this duration

            isActive = false;
            SetTrapVisual(false);
            yield return new WaitForSeconds(inactiveDuration); //turn off the flame for this duration
        }
    }

    private void OnTriggerStay(Collider other)
    {
        if (isActive && other.CompareTag("Player"))
        {
            // Destroys player if the VFX is active and it collides with a player
            Destroy(other.gameObject);
        }
    }

    void SetTrapVisual(bool on)
    {
        if (visualEffect != null)
            visualEffect.SetActive(on);
    }
}
```

8. Attach your `FlameTrap.cs` script to the `FlameTrap` GameObject.

9. Create a new empty GameObject under FlameTrap → name it `FlameFX`. This will make `FlameFX` a child of `FlameTrap`.

Do NOT add any mesh (like a cube). If you already did, delete the Mesh Renderer component.

8. In your FlameTrap.cs, assign FlameFX to the visualEffect field.
9. Drag the `FlameTrap` GameObject into the "Prefabs" folder. 
10. Change the `activeDuration` and `inactiveDuration` variables to your liking in the Unity editor.
11. Test your game! The flame wall should show at first, disappear, then reappear. When it is active, the player will be destroyed if they come into contact with it. If this does not work, check the console for any red error messages.



## Wrap-Up

- **Reflect:**  
Ask Geniuses how it felt to implement their first interactive hazard. Did it behave how they expected? Did the hazard affect the way they moved around the level?

- **Discussion:**
Why are hazards important in a top-down shooter?
What kind of emotions or decisions do hazards provoke in the player?
How can hazards help define the pace and shape of a level?
