# Lesson Plan 4: Sounds & Shine – Final Polish Before Genre Remix

## Overview
With core movement, camera, collectibles, and score display in place, this lesson introduces game audio and final polish steps. Geniuses will learn to enhance player feedback through sounds and game visuals. This is also a chance to reflect on genre remix plans and showcase their evolving game design instincts.

## Objectives
By the end of this session, Geniuses will:
- Add sound effects to their collectibles and player movement.
- Use Unity's AudioSource and AudioClip components effectively.
- Experiment with lighting, skyboxes, and materials for game feel.
- Describe how polish and feedback differ by genre.

## Key Terms

| Term         | Definition                                                                 |
|--------------|----------------------------------------------------------------------------|
| AudioSource  | A Unity component that plays sounds in 2D or 3D space.                    |
| AudioClip    | A sound file (e.g., .wav, .mp3) that can be played by an AudioSource.    |
| Skybox       | A panoramic texture applied to the background of a scene.                |
| Material     | Defines how a surface appears (color, reflectivity, texture) in Unity.   |
| Polish       | The small finishing touches that enhance feel, usability, and fun.       |

## Materials and Prep
- Unity project from Lesson 3 with score and collectibles working
- Library of royalty-free sound effects (or default Unity sounds)
- Optional: Skybox asset from Unity Asset Store or created in-editor
- Quick visual reference for AudioSource inspector setup

## Resources
- [Unity Docs – AudioSource](https://docs.unity3d.com/ScriptReference/AudioSource.html)
- [Unity Docs – Lighting](https://docs.unity3d.com/Manual/LightingSection.html)
- [Unity Asset Store – Free Skyboxes](https://assetstore.unity.com/)

## Learning Activities (Total Time: 55 minutes)

| Activity                  | Description                                                                 | Time |
|--------------------------|-----------------------------------------------------------------------------|------|
| Welcome & Sound Check     | Intro reflection: “What sound makes you *feel* something in a game?”       | 5 min |
| Add AudioSources          | Add and configure AudioSource components on player and collectibles.       | 10 min |
| Update Scripts with Audio | Play sound on pickup and/or movement using `AudioSource.Play()`.           | 10 min |
| Add Polish: Lighting & FX | Change skybox, add ambient lights, customize collectible materials.        | 15 min |
| Playtest Polish & Remix   | Let Geniuses test each other’s scenes and share ideas for next steps.      | 10 min |
| Exit Ticket               | Ask: “What would *polish* mean for a horror game? A rhythm game?”          | 5 min |

## Core Scripts (C#)

### 🎧 Updated `PickUp.cs` with Audio Trigger

```csharp
using UnityEngine;

public class PickUp : MonoBehaviour
{
    public AudioSource pickupSound;

    void OnTriggerEnter(Collider other)
    {
        if (other.CompareTag("Player"))
        {
            if (pickupSound != null)
            {
                pickupSound.Play();
            }

            PlayerController playerController = other.GetComponent<PlayerController>();
            if (playerController != null)
            {
                playerController.AddScore(1);
            }

            // Optional: Delay object deactivation if sound needs to play fully
            gameObject.SetActive(false);
        }
    }
}
```

## 🎮 Optional Additions to PlayerController.cs (For movement sounds or polish)
```csharp
using UnityEngine;
using UnityEngine.UI;

public class PlayerController : MonoBehaviour
{
    public float speed;
    public Text scoreText;
    public AudioSource movementSound;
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

        // Optional: Play movement sound if moving
        if ((moveHorizontal != 0 || moveVertical != 0) && movementSound != null && !movementSound.isPlaying)
        {
            movementSound.Play();
        }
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
- Assign AudioClips via the Inspector. Reinforce the relationship between script and component.
- Encourage sonic storytelling: Can a pickup sound evoke genre tone? Can silence be powerful?
- Let students collaborate on polish ideas—light, shadows, particles, textures.
- This lesson is a great checkpoint for switching from “tutorial mode” to “genre remix mode.”
- Suggest capturing gameplay clips or screenshots to track personal evolution.