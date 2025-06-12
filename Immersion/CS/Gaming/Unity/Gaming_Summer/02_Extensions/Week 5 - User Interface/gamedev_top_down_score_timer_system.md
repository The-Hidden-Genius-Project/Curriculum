# Top-Down Shooter Extension:  Score & Timer System

## Overview

In Week 5, Geniuses will focus on implementing core UI systems that are essential in top-down shooter design—and game development as a whole. These systems communicate crucial information to the player, provide feedback, and guide decision-making. The lessons will cover health bars, ammo/energy displays, minimaps/radar systems, score and timer tracking, and win/lose conditions—all foundational UI mechanics in polished games.

---

## Objectives

- **Track Score and Time:** Geniuses will display the player's score and survival time.
- **Connect Score to Gameplay Events:** Geniuses will add points for defeating enemies or collecting items.
- **Create a Timer Display:** Geniuses will use UI to show elapsed game time.

## Required Materials

- A TextMeshPro score and timer UI on a Canvas.
- PlayerController with event triggers (e.g., enemy kill).

## Step-by-Step Instructions

### Part 1: Score System

```csharp
using TMPro;
using UnityEngine;

public class ScoreSystem : MonoBehaviour
{
    public int score = 0; // Track score
    public TextMeshProUGUI scoreText; // Score UI text

    public void AddScore(int value)
    {
        score += value; // Add value
        scoreText.text = "Score: " + score.ToString(); // Update UI
    }
}
```

### Part 2: Timer System

```csharp
using TMPro;
using UnityEngine;

public class TimerDisplay : MonoBehaviour
{
    public TextMeshProUGUI timerText; // Timer UI
    private float timeElapsed = 0f;

    void Update()
    {
        timeElapsed += Time.deltaTime; // Increase time
        int minutes = Mathf.FloorToInt(timeElapsed / 60f);
        int seconds = Mathf.FloorToInt(timeElapsed % 60f);
        timerText.text = string.Format("{0:00}:{1:00}", minutes, seconds); // Format MM:SS
    }
}
```

## Wrap-Up

- **Reflect:** What happens when players chase high scores?
- **Discussion:** How can we incentivize skillful play through scoring?

---