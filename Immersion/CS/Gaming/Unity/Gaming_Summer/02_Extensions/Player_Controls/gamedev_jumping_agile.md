# Modular Lesson: Extending Player Movement — Jumping & Agile Control

## Overview

This lesson builds directly upon the existing `PlayerController.cs` script that was completed in the Roll-A-Ball tutorial. Now that the Geniuses have reviewed and reimplemented the core logic from that project, we’ll expand on it by adding genre-flexible movement features. These include jumping, mid-air control, and responsive gravity tuning — crucial mechanics for genres like Platformers and Endless Runners.

This module supports the **Week 3: Player Controls** focus in our genre extension arc.

## Objectives

By the end of this lesson, Geniuses will be able to:
- Add jump functionality to their existing `PlayerController.cs` script.
- Implement an in-air control system for tighter gameplay feel.
- Integrate gravity tuning for variable jump heights and fall speeds.
- Test and iterate on movement to align with genre expectations.

## Key Terms

| Term               | Definition                                                                 |
|--------------------|-----------------------------------------------------------------------------|
| Rigidbody          | A Unity physics component that enables forces and collisions.               |
| Ground Check       | A method (like raycasting) to detect if the player is on solid ground.      |
| Jump Buffer        | A small window of time that allows for more forgiving jump inputs.          |
| Fall Multiplier    | Increases gravity while falling for snappier movement.                      |
| Low Jump Multiplier| Applies stronger gravity when the jump button is released early.            |

## Materials and Prep

- A working Unity project with the full Roll-A-Ball tutorial implemented.
- `PlayerController.cs` as completed in the Unity Learn lesson.
- Ground Plane or platform tagged/layered appropriately.
- A physics material (optional) to tweak friction/bounciness.

## Resources

- [Roll-A-Ball Tutorial Project](https://learn.unity.com/project/roll-a-ball)
- Unity Docs: [Rigidbody](https://docs.unity3d.com/ScriptReference/Rigidbody.html), [Raycast](https://docs.unity3d.com/ScriptReference/Physics.Raycast.html)
- Sample gravity tuning references (Celeste, Super Meat Boy, Mario platformers)

## Learning Activities and Time Duration

| Activity                    | Description                                                                  | Time |
|-----------------------------|------------------------------------------------------------------------------|------|
| Revisit Roll-A-Ball Code   | Review current `PlayerController.cs` implementation and key methods          | 5 min |
| Add Ground Check Logic     | Use raycasting or capsule overlap to check for grounded state                | 10 min |
| Extend with Jump Logic     | Add `Jump()` method and vertical physics checks                              | 15 min |
| Add Gravity Tuning         | Modify fall/jump gravity based on velocity and input                         | 10 min |
| In-Air Control             | Fine-tune horizontal motion while airborne                                   | 5 min |
| Playtest and Tune          | Live edit `jumpForce`, `fallMultiplier`, `moveSpeed` and share insights      | 5 min |
| Wrap Discussion            | How would this controller feel in a platformer vs. endless runner?           | 5 min |

---

## Extending the PlayerController Script

⚠️ _This script assumes the Geniuses already have a functional `PlayerController.cs` that handles basic movement with a `Rigidbody` and collects pickups._

### ✍️ Update Section 1: Add new fields at the top of your existing `PlayerController.cs`

```csharp
public float jumpForce = 10f;
public float groundCheckDistance = 1.1f;
public LayerMask groundLayer;
public float fallMultiplier = 2.5f;
public float lowJumpMultiplier = 2f;

private bool isGrounded;
private bool jumpInput;
```

## ✍️ Update Section 2: Add to Update() method to handle input and gravity tuning

```csharp
// Ground check using Raycast
isGrounded = Physics.Raycast(transform.position, Vector3.down, groundCheckDistance, groundLayer);

// Capture jump input
jumpInput = Input.GetButtonDown("Jump");

// Modify gravity during jump/fall for better control
if (rb.velocity.y < 0)
{
    rb.velocity += Vector3.up * Physics.gravity.y * (fallMultiplier - 1) * Time.deltaTime;
}
else if (rb.velocity.y > 0 && !Input.GetButton("Jump"))
{
    rb.velocity += Vector3.up * Physics.gravity.y * (lowJumpMultiplier - 1) * Time.deltaTime;
}
```

## ✍️ Update Section 3: Add to FixedUpdate() to apply jumping logic

```csharp

// Jumping
if (jumpInput && isGrounded)
{
    rb.velocity = new Vector3(rb.velocity.x, jumpForce, rb.velocity.z);
}
```

## Key Considerations
- Make sure your Ground objects are tagged or layered correctly so the raycast detects them.
- Encourage iteration: Geniuses can tune values like jumpForce, fallMultiplier, and lowJumpMultiplier and describe how the changes affect gameplay.
- If the ball shape of the player feels too bouncy or imprecise for this movement style, consider swapping to a capsule or humanoid shape later (optional).
- This movement upgrade lays the groundwork for genre-specific mechanics like double jumps, dashes, or wall jumps in later lessons.

## Next Steps
For Week 4: Additional Gameplay Features, the following modules can build off of this:
- Obstacle & Enemy Collision Detection
- Slide/Dash Mechanics
- Power-Ups or Ability Toggles (e.g., high jump, magnet pickups)
- Genre-Specific Enhancements (e.g., Lanes for Runners, Teleporter logic)