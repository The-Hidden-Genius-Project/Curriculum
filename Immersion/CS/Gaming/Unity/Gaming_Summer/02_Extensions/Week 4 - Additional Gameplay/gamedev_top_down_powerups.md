## Top-Down Shooter Extension: Power-Ups & Temporary Buffs

## Objectives

1. Implement Pickup Power-Ups: Geniuses will create temporary power-up pickups the player can collect.

2. Add Temporary Buff Logic: Geniuses will use coroutines to apply short-term effects.

3. Control Timing of Effects: Geniuses will manage timed behaviors using coroutines.

4. Balance Gameplay with Rewards: Geniuses will consider how power-ups affect difficulty and pacing.

## Overview

Geniuses will build a basic power-up that, when collected, gives the player a temporary boost (e.g., faster movement). The effect will last for a fixed duration and return the player to normal afterward. This lesson introduces timed logic, reward pacing, and gameplay enhancement techniques.

## Required Materials

The Top-Down Shooter Unity project.

A pickup prefab (e.g., floating sphere or glow).

Player GameObject with a controllable movement speed.

## Step-by-Step Instructions

### Part 1: Power-Up Object

Create a new 3D object (e.g., sphere) and name it SpeedBoost.

Add a Collider and set it to Is Trigger.

Create a new script called SpeedBoost.cs and attach it to the object.

using UnityEngine;

public class SpeedBoost : MonoBehaviour
{
    public float boostAmount = 10f; // Amount to increase speed
    public float duration = 5f; // Duration of the boost

    private void OnTriggerEnter(Collider other)
    {
        if (other.CompareTag("Player")) // Check if it's the player
        {
            PlayerController pc = other.GetComponent<PlayerController>();
            if (pc != null)
            {
                pc.StartCoroutine(pc.TemporarySpeedBoost(boostAmount, duration)); // Trigger coroutine
            }

            Destroy(gameObject); // Destroy the pickup after use
        }
    }
}

### Part 2: Add Coroutine to PlayerController

Inside your existing PlayerController script:

public IEnumerator TemporarySpeedBoost(float amount, float duration)
{
    speed += amount; // Increase player speed
    yield return new WaitForSeconds(duration); // Wait for duration
    speed -= amount; // Revert player speed
}

### Wrap-Up

-**Reflect:** Did the boost make the player feel more powerful? What risks or rewards come with short-term power-ups?

-**Discussion:** What other buffs can we add? How do you prevent a power-up from being too overpowered?