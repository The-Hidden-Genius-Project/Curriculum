# Top-Down Shooter Extension: Creating Multiple Arenas/Levels and Defining the Play Area

## Objectives

 - **Expanding the Game Area:** We will expand our game area by adding new scenes and using the scale, rotate, and move tools in Unity. An essential element to top-down shooters are their variety of levels that motivate players to interact with the environment in different ways, creating unique expierences for the player.
 - **Defining the Play Area(s):** Top-down shooters, and most games, have a defined area that players can move around in, so we will define one for our game by updating our `PlayerController.cs` script.
 - **Code Mastery:** Deepen understanding of Unity by utlizing the Scene tools and properties.
 - **Design Flexibility:** Set the stage for further game extensions (e.g., adding shooting or more game modes).

## Overview

 - In this lesson, Geniuses will further develop their (top-down shooter) game with level creation and environment expansion. Each level should have a unique feel to it- the visuals, the sound, the playstyle- where players will be challenged to interact with their environment differently in order to proceed through the levels. This lesson will also cover how to add code that will limit the game area. 

## Required Materials

 - The **Roll‑A‑Ball** Unity project (completed from the previous unit).
 - Familiarity with the Unity Editor, C# basics, and the existing Ball Movement script.
 - Visual Studio (or your preferred code editor for Unity).

---

## Step-by-Step Instructions



### Part 1 - Defining the Play Area: 

- In most games, if not every, there is a limited amount of space where the player is allowed to go. Though the game world may be large, there is an area where the player must remain- this is essentially a "game barrier". For our top-down shooter game, we want to limit how far the player can move within the game environment by adding some scripts to the **PlayerController.cs** script. In the **FixedUpdate()** function of this script, update your code with the following:
  1. Add two new variables to the top of your class:
     ```csharp
        public float xRange;
        public float zRange;
     ```
     https://github.com/user-attachments/assets/bc3f8973-dd2a-4829-a26f-13fd7e0070ad](https://github.com/user-attachments/assets/33a45d66-05b3-4f69-9495-ac1c5fdf2a66
     
  2. Update `PlayerController.cs` with the following: 

```csharp
  private void FixedUpdate()
    {
        //Code from Roll-A-Ball Project (make sure you have this)
        Vector3 movement = new Vector3(movementX, 0.0f, movementY);
        rb.AddForce(movement * speed);

        Vector3 pos = transform.position;
        Vector3 velocity = rb.linearVelocity;

        // Clamp X axis
        if (pos.x < -xRange)
        {
            pos.x = -xRange;
            velocity.x = 0f; // stop movement in X
        }
        else if (pos.x > xRange)
        {
            pos.x = xRange;
            velocity.x = 0f;
        }

        // Clamp Z axis (assuming you're using Y as up, and Z as forward)
        if (pos.z < -zRange)
        {
            pos.z = -zRange;
            velocity.z = 0f; // stop movement in Z
        }
        else if (pos.z > zRange)
        {
            pos.z = zRange;
            velocity.z = 0f;
        }

        // Apply the clamped position and updated velocity
        transform.position = pos;
        rb.linearVelocity = velocity;
    }

```
- From this point, we can determine how far we want our player to move within a specific area by utilizing the Unity Editor and adjusting the xRange and zRange variables inside the `PlayerController` component connected to your player, located in the Inspector:
  
https://github.com/user-attachments/assets/d4e72111-c4cc-4e98-8ad1-929bb6c6528c

- As you change the numbers to your liking, notice where the player can and cannot move. The code above is fixed to keep the player within an "invisible square". There are no physical barriers stopping the player from leaving the area. As you move on to expanding your game area, you can use GameObjects like a sphere to "mark" where those invisible barriers are and use their XYZ coordinates to place objects, then remove them later. We don't want a powerup being outside of the player's reach!



### Part 2 - Creating Multiple Arenas/Levels: 

- We want to keep our players engaged, motivated, and challenged as they progress through the game. To do this, we want to add multiple levels with varying obstacles, mechanics, designs and colors to make the environment lively.
- Start by **expanding our game area** by using the Scale tool to increase the size of the "ground" GameObject we have in the Hierarchy.
- Once you have set up your first level, go to your Scenes folder, click on your current scene, then press Command Key + D, at the same time to duplicate the scene. You should see another scene pop up next to it.
- Geniuses should spend a significant amount of time designing their levels. Have Geniuses manually save their projects frequently as they make changes to their project.
  
https://github.com/user-attachments/assets/a8a2c798-29ec-4407-8489-1020e21eae08

---

## Wrap-Up

- **Reflect:**  
  How would you, as a player, feel if every level were designed the same?
  What makes a player want to progress through the levels?

- **Discussion:**  
  What features of a top-down shooter are similar in other types of games?

- **Next Steps:**  
  Use this as a refresher. Later lessons can build upon this base by extending mechanics (e.g., adding shooter components or dynamic camera transitions).
