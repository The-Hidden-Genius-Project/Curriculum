# Top-Down Shooter Extension: Dodge, Roll, and Dash Mechanics

## Objectives

- **Add Independent Player Abilities:** Geniuses will create a separate dash mechanic script that plugs directly into the player object.
- **Keep Code Modular:** Geniuses will understand the value of breaking scripts into smaller, focused parts.
- **Improve Gameplay Flow:** Geniuses will implement short bursts of movement that improve feel and flow during combat or evasion.
- **Apply Physics-Based Movement:** Geniuses will use Rigidbody and vector logic to push the player in a given direction.

## Overview

To keep your code modular and maintainable, Geniuses will create a separate `PlayerDash.cs` script to handle all dodge/dash/roll behavior. This keeps `PlayerController.cs` focused on movement and input while new abilities can be added and maintained independently. The dash ability allows the player to move in their current direction quickly for a short burst, with a cooldown between uses. This movement style improves survivability and moment-to-moment strategy in top-down shooters.

## Required Materials

- The **Roll‑A‑Ball** Unity project (completed from the previous unit).
- A Player GameObject with a Rigidbody and PlayerController script already working.
- Visual Studio or a C#-compatible editor.

---

## Step-by-Step Instructions

### Part 1: Create the Dash Script

video by it

1. In your **Project > Scripts** folder, right-click and choose **Create > C# Script**.
2. Name it `PlayerDash.cs`.
3. Double-click the script to open it in your code editor.

4. Replace all the code with the following:

```csharp
using UnityEngine;

[RequireComponent(typeof(Rigidbody))]
public class PlayerDash : MonoBehaviour
{
    public float dashForce = 10f;
    public float dashCooldown = 1f;

    private float lastDashTime;
    private Rigidbody rb;

    void Start()
    {
        rb = GetComponent<Rigidbody>();
    }

    void Update()
    {
        if (Input.GetKeyDown(KeyCode.LeftShift) && Time.time - lastDashTime > dashCooldown)
        {
            Dash();
        }
    }

    void Dash()
    {
        lastDashTime = Time.time;

        // Get movement direction based on input
        Vector3 inputDirection = new Vector3(Input.GetAxis("Horizontal"), 0, Input.GetAxis("Vertical")).normalized;

        // If player isn't pressing a direction, dash forward
        if (inputDirection == Vector3.zero)
        {
            inputDirection = transform.forward;
        }

        rb.AddForce(inputDirection * dashForce, ForceMode.VelocityChange);
    }
}
```
### Part 2: Add the Script to the Player
Click on your Player GameObject in the Hierarchy.

Drag and drop the PlayerDash.cs script onto the Inspector panel.

Set your desired Dash Force and Dash Cooldown values in the Inspector (start with 10 and 1).

### Part 3: Test and Adjust
Press Play.

Use WASD to move your player.

Press Left Shift to dash.

If you’re not moving, the player will dash forward.

If you are pressing a direction, the player will dash that way.

Tune the dashForce and dashCooldown values until it feels right.

### Wrap-Up

- **Reflect:**  
Geniuses should consider how separating this mechanic into its own script helped keep their project clean.

- **Discussion:**
How can this modular approach help in team-based projects?
What other mechanics could live in their own scripts (e.g., attack, animation controller, special effects)?
How does a mechanic like dash change how players approach combat or evasion?