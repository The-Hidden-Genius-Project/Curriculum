# Top-Down Shooter Extension: Enemy Mobs & Spawning Systems

## Objectives

- **Create Basic Enemy Units**  
  Geniuses will learn how to create simple enemy prefabs that can be reused in waves.

- **Implement Spawning Logic**  
  Geniuses will build a spawning system that creates enemies at timed intervals.

- **Introduce Coroutine Timing**  
  Geniuses will use coroutines to handle wave timing and enemy intervals.

- **Practice Prefab Reuse**  
  Geniuses will apply prefab systems to populate the world dynamically.

---

## Overview

Geniuses will construct enemy mobs using prefab enemies and a timed spawn system. By using coroutines, the system will spawn enemies every few seconds, creating an increasing sense of challenge. This setup lays the groundwork for enemy AI, wave design, and procedural level growth.

---

## Required Materials

- The Top-Down Shooter Unity project  
- A simple enemy prefab with a **Rigidbody** and **Collider**  
- A designated **SpawnManager** object in the scene  
- Visual Studio or another code editor  

---

## Step-by-Step Instructions

### Part 1: Create an Enemy Prefab

1. In the **Hierarchy**, create a new 3D object (e.g., Capsule) and name it `Enemy`.
2. Add a **Rigidbody** and set `isKinematic` to `true` (or leave it off if you want knockback).
3. Add a **Collider** (Box, Capsule, etc.).
4. *(Optional)* Add a **Material** to visually distinguish enemies.
5. Drag the object into the **Prefabs** folder to turn it into a prefab.
6. Delete it from the scene after creating the prefab.

---

### Part 2: Spawning Script

1. Create an empty `GameObject` named `SpawnManager`.
2. Create a new C# script called `EnemySpawner.cs` and attach it to `SpawnManager`.

```csharp
using System.Collections;
using UnityEngine;

public class EnemySpawner : MonoBehaviour
{
    public GameObject enemyPrefab; // Prefab to spawn
    public Transform[] spawnPoints; // Array of locations to spawn enemies
    public float spawnInterval = 2f; // Time between spawns

    private void Start()
    {
        StartCoroutine(SpawnEnemies()); // Start the spawning loop
    }

    IEnumerator SpawnEnemies()
    {
        while (true)
        {
            int index = Random.Range(0, spawnPoints.Length); // Choose random spawn point
            Transform spawnLocation = spawnPoints[index]; // Get the transform

            Instantiate(enemyPrefab, spawnLocation.position, Quaternion.identity); // Spawn enemy

            yield return new WaitForSeconds(spawnInterval); // Wait before next spawn
        }
    }
}
```
3. In the Inspector, assign the enemy prefab and drag 2–3 empty GameObjects into the spawnPoints array.

### Wrap-Up
-**Reflect:** How does randomizing spawn points make gameplay more dynamic?

-**Discussion:**

How could we make enemies harder over time?

What are different types of enemy spawn behavior?