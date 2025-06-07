# Top-Down Shooter Extension: Implementing Top-Down Shooter Assets and Furthering Design

## Objectives

 - **Implementing Assets into Unity Project:** Unity provides a rich amount of assets available on their website. Geniuses will learn how to implement these into their projects.
 - **How World-building Affects Gameplay:** Geniuses will build levels with varying obstacles and designs to keep the player enegaged and motivated as they progress.
 - **Tech Mastery:** Deepen understanding of Unity by utlizing online assets and importing them into projects.
 - **Design Flexibility:** Set the stage for further game extensions (e.g., adding shooting or more game modes).

## Overview

 - In this lesson, Geniuses will learn to add assets into their game that will support them in building unique environments for their variety of levels. 

## Resources

Creating Unity Prefabs: https://docs.unity3d.com/6000.1/Documentation/Manual/CreatingPrefabs.html

## Required Materials

 - Unity 6 or later

---

## Step-by-Step Instructions

**Ask the Geniuses:** How many lines of code do you think are in a AAA videogame (AAA refers to large videogame publishers like Nintendo, Sony, Microsoft)? Game examples: Fortnite, God of War, Halo, etc.

**Answer:** AAA games, on average, use anywhere from 1 million to 10 million lines of code! 

Now, that is A LOT of code in a single program. Imagine how long it takes to add that code AND design game assets like buildings, terrain, and characters? Luckily, Unity has an Asset Store that allows us to use free and paid assets, we only have to download and import them to our projects. 

### Part 1 - Implementing Assets from Unity Store: 

  1. The following link will take you to Unity's 2D Asset section in their Asset Store: https://assetstore.unity.com/search#cf-ec_category=2d&q=top%20down

  2. Under the "Filters" section where it says "Price", select "Price" and press "Free". Now, all the free 2D top-down assets will appear. 

  **NOTE:** Your game is in a 3D Engine but we are viewing it from the top which makes everything look adjacent, even though they may be at different heights. Be aware of using 2D and 3D assets because they may appear differently in the editor. Frequently test your games and ensure all objects are at the same "Y" level. 

  The instructions below highlight what the video shows: 

  https://github.com/user-attachments/assets/eb5293f5-67bd-4db5-93bb-a0a23c3ede26

  3. Create a "downloads" folder in your "Assets" so you can drag-and-drop your newly downloaded assets in there. 
  4. Find the asset you like, then click on it.
  5. Click on "Add to my Assets".
  6. Press "Accept".
  7. At the top of screen, click "Open in Unity" (if it doesn't appear, open Unity manually, go to Window > My Assets, then click your newly added asset).
  8. Click "Download" on the asset you picked. 
  9. Click "Import to Project".
  10. click "Import". The downloaded asset should now appear in your "Assets" folder in your "Project" section. 



### Part 2 - Designing the Levels: 

  NOTE: To keep our hierarchy uncluttered, have geniuses create an empty gameObject and store items under it. This will reduce the amount of object in the hierarchy at once:

  https://github.com/user-attachments/assets/c8b87af4-9d8d-488c-9c90-a1d0c34a807e

  1. Top-down shooters can be defined by their open and closed level styles. There are times where the player may have open space to move, and spaces where their movement is limited. Mixing the two into your game will increase the challenge and encourage different tactics.

  2. Form chokepoints in your game - small spots that are difficult to move in. Placing a reward or upgrade in that area will encourage the player to explore those areas while challenging them:

  <img width="1214" alt="Image" src="https://github.com/user-attachments/assets/e3dcb535-f7d0-4944-9418-f9fa7299dea0" />

  3. Add Prefabs and Objects from your Assets to the Scene. If you are adding 2D assets, they may appear sideways, so you will need to rotate them:

  https://github.com/user-attachments/assets/cb267f78-319a-4af7-abf7-286d7ddfa7d0

  4. Test your game out, and use the Scale, Rotate, and Move tools to fix your environment to your liking.


## Wrap-Up

- **Reflect:**  
  What advantages/disadvtanges does the player have in open areas in a top-down shooter? How about closed areas?

- **Discussion:**  
  What keeps a player engaged throughout the level?
  How do powerups or rewards play a role in game design?

- **Next Steps:**  
  Use this as a refresher. Later lessons can build upon this base by extending mechanics (e.g., adding shooter components or dynamic camera transitions).
