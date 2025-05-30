# 🔑 Creating Differentiated Pickups (Coins, Keys, Power-Ups)

## Overview

This lesson builds on the basic collectible mechanics from the original Roll-A-Ball tutorial and adds **three distinct types of pickups**:
1. **Coin Pickups** – Collectible currency required to activate teleport pads.
2. **Key Pickups** – One-time items that allow access to restricted gameplay zones.
3. **Power-Up Pickups** – Temporary stat boosts (e.g., movement speed) with visual effects.

## Objectives

By the end of this lesson, Geniuses will:
- Create multiple types of pickups with distinct behaviors.
- Add a `PickupType` enum and assign pickup behaviors using logic branches.
- Implement UI-friendly feedback and a **visual glow effect** using a sine wave intensity for powered-up players.
- Understand the value of game economy and gatekeeping for level progression.

## Key Terms

| Term         | Definition |
|--------------|------------|
| Enum         | A user-defined type that groups named constants (e.g., Coin, Key, PowerUp). |
| Trigger      | A collider that detects interactions without blocking movement. |
| Coroutine    | A Unity function that allows timed behavior over multiple frames. |
| Material Emission | A shader property used to make GameObjects glow or pulse. |

## Materials and Prep

- Unity project with Roll-A-Ball extensions in place
- Materials with emission (or add to Standard Shader)
- Updated `PlayerController` with public speed property
- UI Text or Debug Log for pickup feedback

## Resources

- Unity Docs: [Coroutine](https://docs.unity3d.com/Manual/Coroutines.html)
- Unity Docs: [Material.SetColor](https://docs.unity3d.com/ScriptReference/Material.SetColor.html)
- Unity Roll-A-Ball: [Pick Up Items](https://learn.unity.com/tutorial/moving-the-player#)

---

## Learning Activities and Time Duration

| Activity               | Description                                                                 | Time |
|------------------------|-----------------------------------------------------------------------------|------|
| Setup Pickup Prefabs   | Duplicate and color-code prefab pickups for Coin, Key, and Power-Up        | 10 min |
| Create PickupType Enum | Create script to identify pickup type                                       | 5 min |
| Update Pickup.cs Script| Add logic branches for each pickup behavior                                 | 15 min |
| Power-Up Coroutine     | Script timed boost and glow intensity effect                                | 15 min |
| Playtest + Debug       | Test each pickup in the current level context                               | 5 min |
| Recap + Design Talk    | Discuss what each pickup adds to genre-specific games                      | 5 min |

---

## 🧠 Script 1: `PickupType.cs`

```csharp
public enum PickupType
{
    Coin,
    Key,
    PowerUp
}
```

## 🧠 Script 2: Pickup.cs (Modified from Tutorial)

```csharp
using UnityEngine;

public class Pickup : MonoBehaviour
{
    public PickupType type;
    public float powerUpDuration = 5f;

    private void OnTriggerEnter(Collider other)
    {
        if (other.CompareTag("Player"))
        {
            PlayerController player = other.GetComponent<PlayerController>();

            switch (type)
            {
                case PickupType.Coin:
                    player.AddCoins(1); // Implement this method in PlayerController
                    break;

                case PickupType.Key:
                    player.CollectKey(); // Implement this method in PlayerController
                    break;

                case PickupType.PowerUp:
                    player.StartCoroutine(player.PowerUp(powerUpDuration));
                    break;
            }

            gameObject.SetActive(false);
        }
    }
}
```

## 🔥 Script 3: PlayerController.cs (Power-Up Methods)

```csharp
using UnityEngine;
using System.Collections;

public class PlayerController : MonoBehaviour
{
    // Public speed variables: normal speed and speed when powered up
    public float speed = 10f;
    public float powerUpSpeed = 20f;

    // Internal reference to store the original speed
    private float normalSpeed;

    // Renderer components for controlling visual effects
    private Renderer rend;
    private Material mat;

    // Boolean to track if the player is currently powered up
    private bool isPoweredUp = false;

    // Unity's Start method, called on the frame when the script is enabled
    void Start()
    {
        // Store the original movement speed
        normalSpeed = speed;

        // Get the Renderer component attached to the player
        rend = GetComponent<Renderer>();

        // Get the material so we can change its emission color during power-up
        mat = rend.material;
    }

    /// <summary>
    /// Coroutine that powers up the player for a set duration
    /// Increases speed and makes the player glow using emission intensity
    /// </summary>
    /// <param name="duration">Length of time the power-up lasts</param>
    public IEnumerator PowerUp(float duration)
    {
        isPoweredUp = true;

        // Temporarily increase speed
        speed = powerUpSpeed;

        float elapsed = 0f;

        // While the timer is still running...
        while (elapsed < duration)
        {
            elapsed += Time.deltaTime;

            // Create a pulsing glow using sine wave logic
            float intensity = Mathf.Sin(Time.time * 10f) * 0.5f + 0.5f;

            // Set the emission color to a bright yellow glow
            mat.SetColor("_EmissionColor", Color.yellow * intensity * 2f);

            yield return null; // Wait until the next frame
        }

        // Reset to normal speed
        speed = normalSpeed;

        // Turn off the glow effect
        mat.SetColor("_EmissionColor", Color.black);

        isPoweredUp = false;
    }

    /// <summary>
    /// Adds coin count to the player (placeholder method)
    /// Intended to be called when a Coin-type pickup is collected
    /// </summary>
    /// <param name="amount">The number of coins to add</param>
    public void AddCoins(int amount)
    {
        // TODO: Implement actual coin tracking with UI or game manager
        Debug.Log("Coins: +" + amount);
    }

    /// <summary>
    /// Collects a key item that could be used to unlock teleporters
    /// </summary>
    public void CollectKey()
    {
        // TODO: Store key possession in a boolean or inventory system
        Debug.Log("Key collected!");
    }
}
```

---

## Key Considerations
- Use different colors or shapes to visually distinguish pickup types.
- Add TextMeshPro or UI elements for real-time pickup feedback (optional).
- Ensure player material supports emission color (use HDR Standard Shader or URP).
- Power-ups can be adjusted per genre (longer for slower genres like puzzle, shorter for fast genres like endless runner).
- Consider spawn conditions (e.g., keys only spawn after completing an objective — future lesson idea).

## Extensions
- Use coins to "purchase" UI-based power-ups (add Shop screen).
- Add animation or particle effects to each pickup type.
- Make keys genre-themed (e.g., circuit chips, scrolls, keycards).
- Make Power-Up stackable or level-based for difficulty scaling.

## 💡 Tips for Educators:
- You can prompt your Geniuses to add a UI coin counter using TextMeshPro to track coins in real time.
- The CollectKey() method could be linked to a bool hasKey flag that gets checked in a `Teleporter` script.
- The Mathf.Sin trick is a great segue into discussing time-based animations and shader manipulation later in the curriculum.