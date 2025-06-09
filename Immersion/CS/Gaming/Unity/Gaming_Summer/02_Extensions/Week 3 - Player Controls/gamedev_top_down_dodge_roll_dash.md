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

https://github.com/user-attachments/assets/f99f5355-dea3-42d5-bd57-268cf27d572a

1. In your **Project > Scripts** folder, right-click and choose **Create > C# Script**.
2. Name it `PlayerDash`.
3. Double-click the script to open it in your code editor.

4. Replace all the code with the following:

```csharp
using UnityEngine;
using System.Collections;

[RequireComponent(typeof(Rigidbody))]
public class PlayerDash : MonoBehaviour
{
    public float dashForce ; //how much force is applied to the rigidbody of the player
    public float dashDuration; //how long the dash lasts
    public float dashCooldown; // how long the player must wait until it can dash again
    private bool canDash = true;
    private Rigidbody rb;

    void Start()
    {
        //gives us the player's rigidbody so we can apply physics
        rb = GetComponent<Rigidbody>();
    }

    void Update()
    {
        //if left-shift is pressed and canDash equals true, the player dashes
        if (Input.GetKeyDown(KeyCode.LeftShift) && canDash)
        {
            StartCoroutine(PerformDash());
        }
    }

    private IEnumerator PerformDash()
    {
        canDash = false;
        //calculates the direction so it can boost the player in that direction
        Vector3 inputDirection = new Vector3(Input.GetAxis("Horizontal"), 0, Input.GetAxis("Vertical")).normalized;
        //boosts the player even if they havent chosen a direction yet
        if (inputDirection == Vector3.zero)
            inputDirection = transform.forward;

       // rb.linearVelocity = Vector3.zero; // optional: stop current motion
        rb.AddForce(inputDirection * dashForce, ForceMode.VelocityChange);
        //duration that the dash lasts
        yield return new WaitForSeconds(dashDuration);
        //duration until player can dash again
        yield return new WaitForSeconds(dashCooldown);
        canDash = true;
    }
}

```
### Part 2: Add the Script to the Player

https://github.com/user-attachments/assets/0037f1c5-bab2-4705-a548-4f27ac1e26ff

1. Click on your Player GameObject in the Hierarchy.

2. Attach the `PlayerDash.cs` script onto the player.

3. Set your desired Dash Force, Dash Duration, and Dash Cooldown values in the Inspector (start with 10. 0,1, and 2, respectively).

### Part 3: Test and Adjust

https://github.com/user-attachments/assets/e5408bd0-ff5c-4007-8301-156cd1cbc0b0

1. Press Play.

    i. Use WASD or the arrow keys to move your player.

    ii. Press Left Shift to dash. You will notice the player move a lot quicker in the direction you are going.

    iii. If you’re not moving, the player will dash forward. If you are pressing a direction, the player will dash that way. Tune the dashForce and dashCooldown values until it feels right.

### Wrap-Up

- **Reflect:**  
Geniuses should consider how separating this mechanic into its own script helped keep their project clean.

- **Discussion:**
How can this modular approach help in team-based projects?
What other mechanics could live in their own scripts (e.g., attack, animation controller, special effects)?
How does a mechanic like dash change how players approach combat or evasion?
