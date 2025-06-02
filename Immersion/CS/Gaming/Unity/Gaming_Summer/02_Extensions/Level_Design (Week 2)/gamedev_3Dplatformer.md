# 💥 Unity Roll-A-Ball Genre Extension: Game Reset & Kill Boxes

This lesson teaches Geniuses how to build invisible and visible kill zones into their **Endless Runner** levels. They'll also implement a **Game Reset** mechanic that resets the player, displays a `"Crashed Out!"` UI message, and saves the player's **high score** using Unity's `PlayerPrefs`.

---

## 🧠 Overview

Today, Geniuses will:

- Build **Kill Boxes** that trigger game resets when the player falls or hits dangerous objects.
- Modify existing UI from the Roll-A-Ball game to show a `"Crashed Out!"` message.
- Script a `GameManager` to handle resetting the level.
- Store and display the player's **high score** (number of pickups collected).

> 🕐 This is a single-day lesson broken into **three 1-hour sessions**.

---

## 🎯 Objectives

By the end of this lesson, Geniuses will be able to:

- Use invisible colliders as fall-proof kill zones.
- Add `GameManager` functionality to handle player crashes and delayed resets.
- Display crash messages via the existing UI.
- Store and show high scores using `PlayerPrefs`.
- Begin designing in-level kill boxes as dynamic challenges.

---

## 🗝️ Key Terms

| Term         | Definition |
|--------------|------------|
| **Kill Box** | A trigger collider that resets the game if the player touches it. |
| **Game Manager** | A controller object that handles major game events like resets and UI updates. |
| **Coroutine** | A Unity function that allows timed sequences (e.g., delays). |
| **PlayerPrefs** | Unity’s system for saving small amounts of local data (like high scores). |
| **UI (User Interface)** | Elements the player sees on screen such as text, buttons, or score displays. |

---

## 🧱 Part 1 – Instruction + Live Build (1 Hour)

### 🔧 Unity Editor Instructions

#### Create a Kill Box below the level:

1. `GameObject > 3D Object > Cube`
2. Rename to: `KillBox`
3. Set Scale: `(100, 1, 100)`
4. Position Y: `-10` (beneath the level)
5. Tag it as `"KillBox"`
6. Enable `Is Trigger`, and **disable Mesh Renderer** (invisible)

#### Modify the Existing UI:

- Use the `WinText` or create a new **TMP Text**
- Rename it: `CrashMessage`
- Set text to: `"Crashed Out!"`, then style it
- **Disable by default** (uncheck in Inspector)

#### Create GameManager:

1. Create Empty GameObject: `GameManager`
2. Attach `GameManager.cs` script

#### Set a Respawn Point:

1. On the Player GameObject:
2. Create a child object: `RespawnPoint`
3. Move it to the starting position of the track

---

## 💻 Part 2 – Scripting Kill Boxes & Game Reset (1 Hour)

### `KillBox.cs` (Attach to KillBox or any hazard)

```csharp
using UnityEngine;

public class KillBox : MonoBehaviour
{
    private void OnTriggerEnter(Collider other)
    {
        if (other.CompareTag("Player"))
        {
            GameManager.Instance.PlayerCrashed();
        }
    }
}
```

## `GameManager.cs` (Attach to GameManager)

```csharp
using UnityEngine;
using UnityEngine.SceneManagement;
using TMPro;

public class GameManager : MonoBehaviour
{
    public static GameManager Instance;

    public TextMeshProUGUI crashMessage;
    public TextMeshProUGUI highScoreText;
    public GameObject player;
    public Transform respawnPoint;
    public float resetDelay = 2f;

    private int currentScore = 0;
    private int highScore = 0;

    void Awake()
    {
        if (Instance == null)
        {
            Instance = this;
        } 
        else 
        {
            Destroy(gameObject);
        }

        highScore = PlayerPrefs.GetInt("HighScore", 0);
        UpdateHighScoreUI();
    }

    public void AddPickup()
    {
        currentScore++;
        if (currentScore > highScore)
        {
            highScore = currentScore;
            PlayerPrefs.SetInt("HighScore", highScore);
        }
        UpdateHighScoreUI();
    }

    void UpdateHighScoreUI()
    {
        if (highScoreText != null)
        {
            highScoreText.text = "High Score: " + highScore;
        }
    }

    public void PlayerCrashed()
    {
        crashMessage.gameObject.SetActive(true);
        StartCoroutine(RestartAfterDelay());
    }

    private System.Collections.IEnumerator RestartAfterDelay()
    {
        yield return new WaitForSeconds(resetDelay);

        // Reset player position and movement
        player.transform.position = respawnPoint.position;
        player.GetComponent<Rigidbody>().velocity = Vector3.zero;
        player.GetComponent<Rigidbody>().angularVelocity = Vector3.zero;

        crashMessage.gameObject.SetActive(false);
        currentScore = 0;
    }
}
```

## 🔧 Unity Config

- Tag your **Player GameObject** as `"Player"`
- Attach `KillBox.cs` to:
  - The main **bottom KillBox**
  - Any **obstacle kill zones**
- In the **GameManager** Inspector, connect these references:
  - `CrashMessage` (TextMeshPro UI element)
  - `HighScoreText` (TextMeshPro UI element)
  - `Player` (Roll-A-Ball player object)
  - `RespawnPoint` (Child Transform of the Player)

---

## 🛠️ Part 3 – Independent Build + Creative Time (1 Hour)

### 🎯 Build Goals

- Style the **"Crashed Out!"** text with:
  - Fonts
  - Outlines
  - Glitch effects or animations
- Add a **second KillBox above** the level to prevent infinite launches or vertical glitches
- Build a **sliding trap obstacle** with KillBoxes on either side
- Tweak the **reset delay** to make crashes feel fast or punishing
- Verify that **high scores persist** after resets and across play sessions

---

### 🧠 Educator Prompts

- _"What would make crashing feel more cinematic?"_
- _"How does a high score change the way you play?"_
- _"Where can we hide surprise hazards to challenge player reaction?"_

---

## ✅ End-of-Day Wrap-Up

- 🎮 **Rapid Test & Crash Challenge**:  
  _Who can break their own level on purpose the most stylishly?_
- 📸 **Screenshot your UI** and upload your updated project with high score system
- 🗣️ **Group Reflection**:  
  _“How do clear stakes like ‘score’ or ‘death’ affect how we play?”_

---

## ✍🏾 Considerations for this Lesson

- Geniuses should **reuse and modify** the original Roll-A-Ball UI (`CountText`, `WinText`) to display:
  - **Crash messages**
  - **High scores**
- **Kill boxes** aren’t just failsafes below the level — they become:
  - **Active environmental hazards** (e.g., sliding gates, laser walls)
- Future lessons may introduce:
  - Enemies
  - Traps
  - Hazards that also use `GameManager.PlayerCrashed()`  
  _This lesson lays the foundation._
- For **persistent challenge**, high scores are stored using `PlayerPrefs`:
  - A lightweight method to track top performance across crashes and game sessions

---

## ✊🏾 Final Word

> **Crash creatively.**  
> **Restart with purpose.**  
> **Repeat until mastery.**
