# Top-Down Shooter Extension: Health Bar and Ammo/Energy Display

## Overview

In Week 5, Geniuses will focus on implementing core UI systems that are essential in top-down shooter design—and game development as a whole. These systems communicate crucial information to the player, provide feedback, and guide decision-making. The lessons will cover health bars, ammo/energy displays, minimaps/radar systems, score and timer tracking, and win/lose conditions—all foundational UI mechanics in polished games.

---

## Objectives

- **Create Health Bar UI:** Geniuses will implement a visual health bar that updates in real time.
- **Add Ammo or Energy Display:** Geniuses will show remaining ammo or ability energy.
- **Update UI with Gameplay Events:** Geniuses will connect gameplay actions (e.g., taking damage or firing) to UI elements.
- **Discuss Visual Feedback:** Geniuses will understand how health/ammo visibility affects gameplay strategy.

## Required Materials

- Unity UI system (Canvas, Image, TextMeshPro).
- Player GameObject with health and ammo variables.

## Step-by-Step Instructions

### Part 1: Create the UI Elements

1. Right-click in Hierarchy > UI > Canvas
2. Add an **Image** and name it `HealthBar`.
3. Add another **Image** and name it `AmmoBar` or use a **Text (TMP)** if numeric.
4. Anchor and size them where you want on the screen (e.g., top left).

### Part 2: Create UI Controller Script

```csharp
using UnityEngine;
using UnityEngine.UI;

public class UIController : MonoBehaviour
{
    public Slider healthSlider; // Reference to health bar UI
    public Text ammoText; // Reference to ammo display

    // Updates the health bar value
    public void SetHealth(float current, float max)
    {
        healthSlider.value = current / max; // Normalize value 0-1
    }

    // Updates the ammo text with current count
    public void SetAmmo(int ammo)
    {
        ammoText.text = "Ammo: " + ammo.ToString();
    }
}
```

### Part 3: Hook into PlayerController

In `PlayerController.cs`, add:

```csharp
public UIController uiController; // Reference to UI controller
public float maxHealth = 100f;
public float currentHealth;
public int ammoCount = 10;
```

In `Start()`:

```csharp
currentHealth = maxHealth; // Set starting health
uiController.SetHealth(currentHealth, maxHealth); // Update UI
uiController.SetAmmo(ammoCount); // Show ammo
```

When taking damage or firing:

```csharp
currentHealth -= 10f;
uiController.SetHealth(currentHealth, maxHealth);
```

```csharp
ammoCount--;
uiController.SetAmmo(ammoCount);
```

## Wrap-Up

- **Reflect:** Why is it important for players to see health/ammo at all times?
- **Discussion:** How can we make these UI elements feel more immersive and dynamic?

---