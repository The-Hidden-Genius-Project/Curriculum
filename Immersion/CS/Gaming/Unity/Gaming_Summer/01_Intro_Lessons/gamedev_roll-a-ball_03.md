# Lesson Plan 3: Score Systems and UI – Making the Game React

## Overview
Now that Geniuses can move the player and collect items, it's time to make the game respond with visual feedback. This lesson introduces Unity’s UI Text system and integrates a scoring mechanic tied to the collectible interaction script. Geniuses will learn how to communicate game state to players and customize it for their own style.

## Objectives
By the end of this session, Geniuses will:
- Add a UI Text element to display the player’s score.
- Edit the PickUp script to increment the score on collection.
- Use public variables and script-to-UI communication via the Unity Inspector.
- Discuss how score systems can be remixed for genre variety.

## Key Terms

| Term           | Definition                                                                 |
|----------------|----------------------------------------------------------------------------|
| UI Text        | A Unity GameObject that displays text on the screen for the user.         |
| Variable Scope | The accessibility of a variable across different scripts or methods.       |
| Public Variable| A variable that can be edited in the Unity Inspector or accessed by other scripts. |
| Score Manager  | A script or class that tracks and displays the player's points.            |

## Materials and Prep
- Unity project from Lesson 2 open and functional
- Visual aid showing script-object linking through the Inspector
- Optional: Example screenshots of different scoring UIs from games (arcade, RPG, puzzle)

## Resources
- [Unity Learn – Roll-a-Ball](https://learn.unity.com/project/roll-a-ball)
- [Unity Docs – UI Text](https://docs.unity3d.com/2019.4/Documentation/Manual/script-Text.html)
- [Unity UI Toolkit Docs](https://docs.unity3d.com/Manual/UIElements.html) *(Advanced Reference)*

## Learning Activities (Total Time: 55 minutes)

| Activity                   | Description                                                                 | Time |
|---------------------------|-----------------------------------------------------------------------------|------|
| Icebreaker Prompt         | “What’s your favorite type of score in a game?” (currency, XP, trophies, etc.) | 5 min |
| Add UI Text Object        | Instructor demo: Add and position a UI Text for displaying score.           | 10 min |
| Guided Scripting – Score  | Modify `PickUp.cs` and add `PlayerController.cs` variables to manage score. | 15 min |
| Inspector Linking         | Connect scripts to UI elements using the Unity Inspector.                   | 10 min |
| Playtest and Style        | Geniuses test scoring, change font/color/position of UI Text.               | 10 min |
| Genre Remix Share-Out     | Ask: “How would this score system change for your genre?”                   | 5 min |

## 🎯 Step-by-Step: Setting Up the UI Canvas and Anchoring Score Text

In this section, we'll walk through how to create a UI system that displays the player's score using **TextMeshPro** (TMP), which gives us high-quality, flexible text rendering in Unity. The UI Canvas will act as the 2D layer on top of your 3D gameplay, and the text object will update dynamically as the player collects pickups.

### 🧱 1. Create the Canvas and TextMeshPro Object
1. In the **Hierarchy**, right-click and go to: UI → Canvas
- This will also create an **EventSystem** if one doesn’t exist—keep it.

2. With the **Canvas** selected:
- Change the **Render Mode** (in the Inspector) to `Screen Space - Overlay`.
- Leave the **Canvas Scaler** settings at default for now.

3. With the **Canvas** selected, right-click it and go to: UI → Text - TextMeshPro

4. If this is your first time using TMP in the project, Unity will prompt you to **import the TMP Essentials**—click “Import.”

### ✏️ 2. Rename & Position the Text
1. Rename the new TMP text object to: `ScoreText`
2. In the **Rect Transform** component (top of Inspector), click the **Anchor Presets** square:
- Hold down **Option + Shift** (Mac) or **Alt + Shift** (Windows)
- Click the **top-left** anchor preset (↖️)

> ⌨️ **Shortcut Reminder:**  
> To **lock** the position and pivot of the text box to a screen corner using the Anchor Presets, always hold **Option + Shift** on Mac (or **Alt + Shift** on Windows) and then click the desired anchor.

3. After anchoring:
- Set the **Position X** to `15`
- Set the **Position Y** to `-15` to tuck it slightly in from the corner

4. Change the placeholder text from "New Text" to something like: "Score: 0"

5. Adjust the **Font Size**, **Alignment**, and **Color** to your liking:
- Alignment: Left-aligned horizontally, Center-aligned vertically
- Font Size: Try `36` for visibility

### 🧩 3. Add a Canvas Group (Optional, for future FX)
This step isn't necessary yet, but if you plan to fade UI elements in/out later:
- Select the Canvas or the ScoreText
- In the Inspector, click `Add Component → Canvas Group`

This makes it easy to control **opacity**, **interactivity**, and **visibility** via script later on.

Once the UI is visually set up, we’ll now move on to scripting how the score will update during gameplay.

---

## Core Scripts (C#)

### 📦 Modified `PickUp.cs`

```csharp
using UnityEngine;

public class PickUp : MonoBehaviour
{
    void OnTriggerEnter(Collider other)
    {
        if (other.CompareTag("Player"))
        {
            PlayerController playerController = other.GetComponent<PlayerController>();
            if (playerController != null)
            {
                playerController.AddScore(1);
            }
            gameObject.SetActive(false);
        }
    }
}
```
## 🕹️ Updated PlayerController.cs (with Score Management)
```csharp
using UnityEngine;
using UnityEngine.UI;

public class PlayerController : MonoBehaviour
{
    public float speed;
    public Text scoreText;
    private int score;

    private Rigidbody rb;

    void Start()
    {
        rb = GetComponent<Rigidbody>();
        score = 0;
        SetScoreText();
    }

    void FixedUpdate()
    {
        float moveHorizontal = Input.GetAxis("Horizontal");
        float moveVertical = Input.GetAxis("Vertical");
        Vector3 movement = new Vector3(moveHorizontal, 0.0f, moveVertical);
        rb.AddForce(movement * speed);
    }

    public void AddScore(int value)
    {
        score += value;
        SetScoreText();
    }

    void SetScoreText()
    {
        scoreText.text = "Score: " + score.ToString();
    }
}
```
## Key Considerations
- Geniuses may need help dragging the UI Text into the scoreText slot in the Inspector—walk through it slowly.
- Use the AddScore() function to encourage encapsulation—this is a good intro to programming best practices.
- Help students personalize score mechanics to reflect genre shifts (e.g., rename "Score" to "Energy", "Cash", "Respect", etc.).
- For Geniuses interested in design, suggest alternative UI placements and fonts (consider screen resolution and visibility).