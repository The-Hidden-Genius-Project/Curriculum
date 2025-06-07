# Top-Down Shooter Extension: Mini-Map or Radar

## Overview

In Week 5, Geniuses will focus on implementing core UI systems that are essential in top-down shooter design—and game development as a whole. These systems communicate crucial information to the player, provide feedback, and guide decision-making. The lessons will cover health bars, ammo/energy displays, minimaps/radar systems, score and timer tracking, and win/lose conditions—all foundational UI mechanics in polished games.

---

## Objectives

- **Create Basic Radar UI:** Geniuses will create a mini radar that tracks enemy positions.
- **Display Nearby Enemies:** Geniuses will visualize enemies using icons.
- **Understand World-to-UI Conversion:** Geniuses will understand mapping 3D space to UI.

## Required Materials

- Enemy prefab with tag.
- UI Canvas with Image component (Radar dot).

## Step-by-Step Instructions

### Part 1: Setup Radar System

1. Create a new **Canvas** and an empty GameObject `RadarSystem`.
2. Inside, add a Panel and name it `Radar`.
3. Add a child Image to serve as the `PlayerIcon`.
4. Create a prefab Image for `EnemyIcon`.

### Part 2: Radar Script

```csharp
using UnityEngine;
using UnityEngine.UI;
using System.Collections.Generic;

public class RadarSystem : MonoBehaviour
{
    public Transform player; // Player position
    public GameObject radarDotPrefab; // Icon to show enemy
    public RectTransform radarPanel; // UI Panel
    public float radarRange = 30f; // Distance radar shows

    private List<GameObject> activeDots = new List<GameObject>();

    void Update()
    {
        foreach (GameObject dot in activeDots) Destroy(dot); // Clear old dots
        activeDots.Clear();

        GameObject[] enemies = GameObject.FindGameObjectsWithTag("Enemy"); // Get all enemies

        foreach (GameObject enemy in enemies)
        {
            Vector3 offset = enemy.transform.position - player.position; // Get distance to enemy
            if (offset.magnitude > radarRange) continue; // Skip if too far

            Vector2 radarPos = new Vector2(offset.x, offset.z); // 2D projection
            GameObject dot = Instantiate(radarDotPrefab, radarPanel);
            dot.GetComponent<RectTransform>().anchoredPosition = radarPos;
            activeDots.Add(dot);
        }
    }
}
```

## Wrap-Up

- **Reflect:** How does a radar affect the pacing of exploration?
- **Discussion:** Could you create stealth systems or fog-of-war using this?

---