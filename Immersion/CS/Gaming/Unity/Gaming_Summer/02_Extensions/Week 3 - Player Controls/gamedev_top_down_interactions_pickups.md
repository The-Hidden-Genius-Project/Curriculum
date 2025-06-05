# Top-Down Shooter Extension: Interact and Pickup System

## Objectives

- **Create Pickups and Interactables:** Geniuses will design world objects that can be picked up, touched, or interacted with by the player.
- **Use Triggers and Tags:** Geniuses will apply Unity’s `OnTriggerEnter()` and tag system to detect interactions.
- **Trigger Effects on Contact:** Geniuses will write scripts that reward, heal, or empower the player upon collision.
- **Build an Expandable System:** Geniuses will structure their interaction code in a way that supports future growth (e.g., inventory or power-ups).

## Overview

In this lesson, Geniuses will build an interaction system that allows the player to pick up objects like coins, potions, or power-ups simply by walking into them. They’ll practice creating trigger colliders, tagging objects, and writing scripts that detect and respond to player collision. This mechanic is foundational to nearly every genre and can be easily expanded to include UI, inventory, or story systems in future projects. For now, the focus will be on rewarding the player by destroying the pickup object and optionally updating the console or player stats.

## Required Materials

- The **Roll‑A‑Ball** Unity project (or current top-down shooter project).
- A Player GameObject with Rigidbody and Collider.
- Visual Studio or another code editor.
- A pickup prefab (e.g., sphere, capsule, or custom model).

---

## Step-by-Step Instructions

### Part 1: Create the Pickup Object

video by it

1. In the **Hierarchy**, right-click and create a new **3D Object > Sphere**.
2. Rename it to `"Pickup"` or something descriptive (e.g., `"HealthPack"`).
3. Scale it down slightly (e.g., `0.5, 0.5, 0.5`) so it feels like a smaller item.
4. Add a **Collider** component (Box, Sphere, or Mesh).
   - Make sure **"Is Trigger"** is checked.
5. Add a **Tag** (or use Unity’s built-in **"Pickup"** or **"Collectible"** tag — or create your own).
6. (Optional) Add a glowing material, animation, or spinning script to give it visual feedback.
7. Drag the object into your **Prefabs** folder to reuse it across your game.

---

### Part 2: Create the Pickup Script

video by it

1. Create a new script called `Pickup.cs` and attach it to your pickup prefab.

2. Add the following code:

```csharp
using UnityEngine;

public class Pickup : MonoBehaviour
{
    public string targetTag = "Player";

    void OnTriggerEnter(Collider other)
    {
        if (other.CompareTag(targetTag))
        {
            Debug.Log("Picked up by player!");
            Destroy(gameObject); // remove pickup after contact
        }
    }
}
```