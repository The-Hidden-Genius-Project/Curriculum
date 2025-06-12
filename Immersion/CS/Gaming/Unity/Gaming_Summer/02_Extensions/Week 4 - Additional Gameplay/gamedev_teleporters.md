# ۞ Creating Simple Teleporters for Multi-Room Level Design

## Overview

This lesson builds on prior level design and movement work by introducing **teleportation mechanics**. Geniuses will create a reusable **Teleporter prefab** that transports the player from one area to another, enabling verticality, hidden zones, and nonlinear progression. These teleporters will serve as both a practical mechanic and a level design tool for extending their game world into multiple interconnected spaces.

## Objectives

By the end of this lesson, Geniuses will:
- Understand how to use Unity’s collision and trigger system for teleportation.
- Build a reusable `Teleporter` script that warps the player to a paired destination.
- Apply this mechanic to create multi-room level layouts.
- Customize teleport destinations using public references for flexibility.

## Key Terms

| Term           | Definition                                                                 |
|----------------|-----------------------------------------------------------------------------|
| Prefab         | A reusable GameObject template that can be instantiated or placed in scenes.|
| Trigger Collider | A collider that doesn't physically block objects but detects overlap events.|
| Transform       | A component in Unity that stores position, rotation, and scale.            |
| Teleportation   | The instantaneous movement of a player or object from one location to another.|

## Materials and Prep

- Unity project with existing Roll-A-Ball gameplay implemented.
- Sample "room" GameObjects or prefabs (platforms, walls, floors).
- A simple teleport pad graphic or model (optional).
- Player tagged with `"Player"` in the Inspector.

## Resources

- Unity Docs: [OnTriggerEnter](https://docs.unity3d.com/ScriptReference/Collider.OnTriggerEnter.html)
- Unity Learn: [Roll-a-Ball Tutorial](https://learn.unity.com/project/roll-a-ball)
- Optional Inspiration: Portal, Zelda temples, classic Mega Man or Metroid level design

---

## Learning Activities and Time Duration

| Activity                    | Description                                                                  | Time |
|-----------------------------|------------------------------------------------------------------------------|------|
| Scene Setup: Multi-Rooms   | Add floating rooms/platforms at different heights or nearby in 3D space       | 10 min |
| Design Teleport Pads       | Create a "pad" object with a visible shape and collider set as "Trigger"      | 10 min |
| Scripting Teleporters      | Add and explain the `Teleporter.cs` script for moving players on trigger      | 15 min |
| Prefab Creation            | Convert teleporters into reusable prefabs with customizable destinations      | 5 min |
| Playtest & Debug           | Test teleport logic between rooms, debug position issues                     | 10 min |
| Reflect & Wrap             | Discuss genre uses: puzzles, warp zones, nonlinear levels                    | 5 min |

---

## ✍️ C# Script: `Teleporter.cs`

```csharp
using UnityEngine;

public class Teleporter : MonoBehaviour
{
    public Transform destination; // Drop the destination pad here in the Inspector

    private void OnTriggerEnter(Collider other)
    {
        if (other.CompareTag("Player"))
        {
            // Optional: add teleport effect or sound here
            other.transform.position = destination.position;
        }
    }
}
```

---

## Scene Design Tips
- Each teleport pad should have:
    - A visible base (e.g., cylinder, disc, glowy texture)
    - A Collider set to Is Trigger
    - The Teleporter.cs script with a paired pad's Transform assigned
- Use clear visual language to show the player what is a teleport pad.
- Drop multiple “rooms” or zones into your scene using prefab variations.
    - Try creating vertical space: floating platforms above/below.
    - Try distant lateral spaces: rooms floating across a chasm or void.
- Consider layering challenges: the teleporter might require collecting a key first (future lesson).

## Key Considerations
- If teleporting seems jerky or doesn’t work, check:
    - The Player’s tag is set to "Player"
    - The Trigger collider is properly sized and checked
    - The destination pad exists in the scene and is assigned
- You can build bi-directional teleporters by giving both pads a script with the other as their destination.
- Think about using lighting, particle effects, or sound to make teleporters more exciting (future polish week!)

## Extensions
- Add teleport cooldowns to prevent instant re-triggering.
- Use animations or particle effects for teleport entrance/exit.
- Add conditions to teleport (e.g., only if pickups collected).
- Introduce dynamic destinations (e.g., teleport goes to Room A or B based on game state).