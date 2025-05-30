# 🤔 Creating Conditional Teleporter Pads

## Overview
In this lesson, Geniuses will extend their existing Roll-A-Ball project by creating a **teleportation mechanic** that allows players to move between separate parts of the level. These teleporters can be activated only when the player has collected either enough **coin-type pickups** or a **key-type pickup**. This allows for gated progression and more intentional level flow design.

## Objectives
- Understand and implement object-to-object interaction using Unity triggers.
- Create teleport pads that move the player between locations.
- Add conditional access based on the collection of coins or keys.
- Practice spatial design by placing new "rooms" (floating platforms, higher areas, etc.)

## Key Terms
| Term              | Definition                                                                 |
|-------------------|----------------------------------------------------------------------------|
| Teleportation     | Instant movement of a player from one point to another in the game world. |
| Trigger Collider  | A collider that detects entry without physics collisions.                  |
| Tag               | A Unity label used to identify game objects for interaction.               |
| Bool (Boolean)    | A true/false variable used to track states like "has key" or "is unlocked".|

## Materials and Prep
- Roll-A-Ball project with extended `PlayerController`
- Unity Editor (6.0+ recommended)
- TeleporterPad prefab (or create a simple cylinder/cube with visible indicators)
- One additional platform area in the level (destination)

## Resources
- Unity Docs: [Triggers](https://docs.unity3d.com/Manual/CollidersOverview.html)
- Unity Docs: [Transform](https://docs.unity3d.com/ScriptReference/Transform.html)

## Learning Activities and Time Duration

### Activity 1 – Teleporter Prefab Setup (15 mins)
- Create a teleport pad with a cylinder or cube and apply a unique material.
- Attach a `BoxCollider` set to **Is Trigger**.
- Tag the pad with `"Teleporter"`.

### Activity 2 – Scripting the TeleporterPad.cs (20 mins)
Introduce the following script and explain how it:
- Teleports the player on contact.
- Checks if a key or enough coins have been collected before teleporting.

## TeleporterPad.cs (supercedes the `Teleporter.cs` script in another lesson)

```csharp
using UnityEngine;

public class TeleporterPad : MonoBehaviour
{
    public Transform destinationPad;        // Target pad to teleport to
    public bool requiresKey = false;        // Is a key needed to activate?
    public int requiredCoins = 0;           // Or a minimum number of coins?

    private void OnTriggerEnter(Collider other)
    {
        if (other.CompareTag("Player"))
        {
            PlayerController player = other.GetComponent<PlayerController>();

            if (player != null)
            {
                // Basic coin requirement check
                if (requiredCoins > 0 && player.coinCount < requiredCoins)
                {
                    Debug.Log("You need more coins to use this teleporter!");
                    return;
                }

                // Key check if required
                if (requiresKey && !player.hasKey)
                {
                    Debug.Log("You need a key to use this teleporter!");
                    return;
                }

                // Teleport player to destination
                player.transform.position = destinationPad.position;
                Debug.Log("Teleported!");
            }
        }
    }
}
```

## Activity 3 – Update PlayerController.cs to Support Coins and Keys (10 mins)
Make sure these variables and methods are added to your existing PlayerController.cs:

```csharp

public int coinCount = 0;
public bool hasKey = false;

public void AddCoins(int amount)
{
    coinCount += amount;
    Debug.Log("Coins: " + coinCount);
}

public void CollectKey()
{
    hasKey = true;
    Debug.Log("Key collected!");
}
```

---

## Activity 4 – Test, Place More Pads, and Get Creative! (10 mins)
Encourage Geniuses to:
- Place multiple teleport pads.
- Set up puzzle-like conditions to enter new "rooms."
- Add visible clues (color, animation, sound) for locked vs. active teleporters.

## Key Considerations
- Use this as a hands-on example of game design thinking: gating access creates tension and choice.
- Encourage exploration: let Geniuses position destination rooms creatively (above/below/around).
- Teleport pads can be reused later in UI, checkpoints, or boss arenas.
- This introduces conditional logic and modular level design, both crucial in game dev.
- ✅ Use only the newer TeleporterPad.cs if:
    - You want conditional teleporting (e.g., player must collect coins or keys first).
    - Your game has multiple pads with different requirements.
    - You want more control over gameplay progression and pad behavior.
    - You're designing puzzle-like environments or layered levels.
- This version is more flexible and essentially supersedes the earlier, simpler version.