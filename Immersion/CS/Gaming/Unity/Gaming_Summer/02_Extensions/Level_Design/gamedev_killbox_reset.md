# 💥 Unity Roll-A-Ball Genre Extension: Game Reset & Kill Boxes

This lesson teaches Geniuses how to build invisible and visible kill zones into their Endless Runner levels. They'll also implement a Game Reset mechanic that resets the player, displays a "Crashed Out" UI message, and saves the player's high score using Unity's PlayerPrefs.

---

## 🧠 Overview

Today, Geniuses will:

- Build Kill Boxes that trigger game resets when the player falls or hits dangerous objects.
- Modify existing UI from the Roll-A-Ball game to show a "Crashed Out" message.
- Script a GameManager to handle resetting the level.
- Store and display the player's **high score** (number of pickups collected).

This is a **single-day lesson** broken into three 1-hour sessions.

---

## 🎯 Objectives

By the end of this lesson, Geniuses will be able to:

- Use invisible colliders as fall-proof kill zones.
- Add GameManager functionality to handle player crashes and delayed resets.
- Display crash messages via the existing UI.
- Store and show high scores using PlayerPrefs.
- Begin designing in-level kill boxes as dynamic challenges.

---

## 🗝️ Key Terms

- **Kill Box**: A trigger collider that resets the game if the player touches it.
- **Game Manager**: A controller object that handles major game events like resets and UI.
- **Coroutine**: A special Unity function that allows timed sequences (like delays).
- **PlayerPrefs**: Unity’s system for saving small amounts of data locally (e.g., high scores).
- **UI (User Interface)**: Elements the player sees on screen like text or scores.

---

## 🧱 Part 1 – Instruction + Live Build (1 Hour)

### Unity Editor Instructions

1. **Create a Kill Box below the level**:
   - GameObject > 3D Object > Cube
   - Rename to `KillBox`
   - Scale: (100, 1, 100)  
   - Position: Y = -10 (beneath the level)
   - Tag it as "KillBox"
   - Enable "Is Trigger", and **disable Mesh Renderer** (invisible)

2. **Modify the existing UI**:
   - Use the `WinText` or create a new TMP Text and rename to `CrashMessage`
   - Set text to **“Crashed Out!”** and style it
   - Disable by default (uncheck in Inspector)

3. **Create a new empty GameObject** called `GameManager`:
   - Attach new `GameManager.cs` script

4. **Set a Respawn Point**:
   - On the Player GameObject, create a child object called `RespawnPoint`
   - Move it to the track start position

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

### `GameManager.cs` (Attach to GameManager)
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

### Unity Config

- Tag your Player GameObject as `"Player"`
- Attach `KillBox.cs` to your main bottom KillBox and any obstacle kill zones
- Connect references in the GameManager Inspector:
  - `CrashMessage` (TextMeshPro)
  - `HighScoreText` (TextMeshPro)
  - `Player` (Roll-A-Ball object)
  - `RespawnPoint` (child Transform)

---

## 🛠️ Part 3 – Independent Build + Creative Time (1 Hour)

### Build Goals

- Style the **Crashed Out!** text with fonts, outlines, or glitch effects.
- Add a **second KillBox above** the level to prevent infinite launches.
- Build a **sliding trap** obstacle with a KillBox on either side.
- Tweak the delay to make resets feel either **fast** or **punishing**.
- Verify that **high scores persist** after resets and across sessions.

### Educator Prompts

- "What would make crashing feel more cinematic?"
- "How does a high score change the way you play?"
- "Where can we hide surprise hazards to challenge player reaction?"

---

## ✅ End-of-Day Wrap-Up

- Rapid test & crash challenge: who can break their own level on purpose the most stylishly?
- Screenshot your UI and upload your updated project with high score system.
- Group Reflection: “How do clear stakes like ‘score’ or ‘death’ affect how we play?”

---

## ✍🏾 Considerations for this Lesson

- Geniuses should reuse and **modify the original UI** (`CountText`, `WinText`) from their Roll-A-Ball project to display crash messages and high scores.
- Kill boxes are not only **fail-safes below the level**, but can become active **obstacles** in the environment (like sliding gates or laser walls).
- Future lessons may introduce **hazards, enemies, or traps** that also use the `GameManager.PlayerCrashed()` function — this lesson lays the groundwork.
- For persistence of challenge, we **store a high score** using `PlayerPrefs` — a lightweight way to track top performance between deaths or even sessions.

✊🏾 *Crash creatively. Restart with purpose. Repeat until mastery.*
