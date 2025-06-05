# Top-Down Shooter Extension: Weapon Variety and Fire Styles

## Objectives

- **Create Multiple Weapon Types:** Geniuses will build different projectile types, each with its own behavior or visual style.
- **Expand Fire Mechanics:** Geniuses will learn how to structure their code to allow weapon switching and modular weapon logic.
- **Encourage Strategic Gameplay:** Geniuses will reflect on how different weapons support different playstyles (e.g., burst fire vs. spread shot).
- **Use Prefabs Creatively:** Geniuses will explore how prefab variations unlock new player abilities with minimal extra code.

## Overview

Geniuses will expand their shooting system by adding variety to their projectiles and weapon types. Rather than just firing one generic sphere, players will be able to fire rockets, spread shots, or slow heavy projectiles. Geniuses will modify the projectile system to work with different prefabs, set up basic weapon switching, and customize how different weapons behave. These systems are foundational in most action games, giving the player meaningful choices and personality in how they play.

## Required Materials

- A working **FireProjectile()** system from a previous lesson.
- A **Player GameObject** with existing firing capabilities.
- Multiple projectile prefabs (e.g., sphere, capsule, custom mesh, etc.).
- Unity Editor + Visual Studio.

---

## Step-by-Step Instructions

### Part 1: Create New Projectile Prefabs

video by it

1. Duplicate your existing projectile prefab in the **Project > Prefabs** folder.
2. Rename the copies:
   - `FastProjectile`
   - `SlowHeavyProjectile`
   - `SpreadProjectile`
3. Customize each one:
   - Change **Material/Color**.
   - Adjust **Rigidbody.mass**, **speed**, or **collider size**.
   - (Optional) Add a particle trail or sound effect to each prefab.

---

### Part 2: Set Up Weapon Switching

video by it

1. In your player shooting script (`PlayerShooting.cs` or similar), add an array of projectile prefabs:

```csharp
public GameObject[] projectilePrefabs;
private int currentWeaponIndex = 0;
