### Top-Down Shooter Extension: Combo System / Score Multiplier

Objectives

Track Consecutive Hits: Geniuses will implement a combo tracker that rewards fast action.

Apply Score Multiplier: Geniuses will multiply points based on combo level.

Use Coroutines to Reset Timer: Geniuses will use timed logic to reset combo chain.

Encourage Aggressive Play: Geniuses will design around high-risk, high-reward mechanics.

Overview

Geniuses will build a simple combo system that increases score multiplier when enemies are defeated quickly in succession. If the player waits too long between hits, the combo resets. This adds tension and encourages aggressive, accurate play.

Required Materials

PlayerController with score tracking.

Enemy prefab that can be destroyed.

Text UI for displaying combo and score.

Step-by-Step Instructions

Part 1: Combo Logic in PlayerController

Add these variables to your PlayerController:

public int score = 0; // Total score
public int combo = 0; // Current combo count
public float comboResetTime = 3f; // Time to keep combo alive
private Coroutine comboCoroutine; // Reference to active combo timer

Part 2: Method to Add Score

public void AddScore(int amount)
{
    combo++; // Increase combo counter
    score += amount * combo; // Multiply score by combo count

    if (comboCoroutine != null)
    {
        StopCoroutine(comboCoroutine); // Stop existing combo timer
    }
    comboCoroutine = StartCoroutine(ResetComboAfterDelay()); // Start a new timer
}

IEnumerator ResetComboAfterDelay()
{
    yield return new WaitForSeconds(comboResetTime); // Wait
    combo = 0; // Reset combo if no further action
}

Part 3: Hook Into Enemy Death

In your enemy script (e.g., EnemyHealth.cs):

void Die()
{
    PlayerController pc = FindObjectOfType<PlayerController>();
    if (pc != null)
    {
        pc.AddScore(10); // Call score method with base points
    }
    Destroy(gameObject); // Destroy the enemy
}

Wrap-Up

Reflect: How does a combo system change how you play the game?

Discussion: What happens if the multiplier gets too high? How would you balance it? Could enemies also gain buffs over time?

