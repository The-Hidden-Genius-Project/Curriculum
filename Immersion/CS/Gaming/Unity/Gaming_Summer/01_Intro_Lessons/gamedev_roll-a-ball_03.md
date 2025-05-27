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