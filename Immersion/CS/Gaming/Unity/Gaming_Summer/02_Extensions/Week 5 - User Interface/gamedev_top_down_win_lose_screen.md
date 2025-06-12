# Top-Down Shooter Extension: Win/Lose Screen

## Overview

In Week 5, Geniuses will focus on implementing core UI systems that are essential in top-down shooter design—and game development as a whole. These systems communicate crucial information to the player, provide feedback, and guide decision-making. The lessons will cover health bars, ammo/energy displays, minimaps/radar systems, score and timer tracking, and win/lose conditions—all foundational UI mechanics in polished games.

---

## Objectives

- **Detect End Conditions:** Geniuses will check for win/lose triggers.
- **Display End Game UI:** Geniuses will show a screen and message when the game ends.
- **Pause or Reset Gameplay:** Geniuses will pause action and offer replay/reset options.

## Required Materials

- Canvas with `WinPanel` and `LosePanel` (initially disabled).

## Step-by-Step Instructions

### Part 1: Game End Logic

In your `PlayerController.cs`, add:

```csharp
public GameObject losePanel; // Assign in Inspector

private void OnCollisionEnter(Collision collision)
{
    if (collision.gameObject.CompareTag("Enemy"))
    {
        losePanel.SetActive(true); // Show lose screen
        Time.timeScale = 0f; // Pause game
    }
}
```

### Part 2: Win Trigger Example

Create an empty GameObject and add:

```csharp
public class WinTrigger : MonoBehaviour
{
    public GameObject winPanel; // UI win screen

    private void OnTriggerEnter(Collider other)
    {
        if (other.CompareTag("Player"))
        {
            winPanel.SetActive(true); // Show win screen
            Time.timeScale = 0f; // Pause game
        }
    }
}
```

## Wrap-Up

- **Reflect:** How does feedback on victory or loss improve user experience?
- **Discussion:** What makes a satisfying ending? How can endings reflect player skill or effort?
