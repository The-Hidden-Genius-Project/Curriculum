# 🏜️ Endless Terrain System

## Overview
This lesson teaches Geniuses how to simulate an infinite game world by continuously recycling terrain tiles. Rather than moving the player forward, the world scrolls backward, giving the illusion of infinite movement — a foundational mechanic for Endless Runner games.

## ✅ Objectives
By the end of this module, Geniuses will:
- Understand the concept of "fake motion" by moving the terrain instead of the player
- Create reusable terrain tiles that scroll toward the player
- Implement a basic terrain recycling system using position resets

## 🔍 Key Terms

| Term           | Definition                                                                 |
|----------------|----------------------------------------------------------------------------|
| Tile (Prefab)  | A reusable piece of terrain used to build the endless game world           |
| Scroll Speed   | The rate at which terrain moves backward along the Z-axis                  |
| Recycle Point  | A position behind the player where tiles are reset to the front            |
| Object Pooling | Reusing inactive game objects to reduce memory and CPU overhead            |

## 🛠️ Materials and Prep

- Unity project with a player and 3-lane lane system already working
- At least **3 identical floor tiles**, stretched on the X and Z axes (e.g., 10x10 or 20x10)
- Place all tiles in a row (along the Z-axis) to start
- Create a new **Empty GameObject** called `TileManager` to manage recycling

## Resources
- Unity Docs: [Transform.Translate](https://docs.unity3d.com/ScriptReference/Transform.Translate.html)
- Unity Docs: [Prefabs](https://docs.unity3d.com/Manual/Prefabs.html)
- Object Pooling Overview: [Unity Learn Module](https://learn.unity.com/tutorial/object-pooling)

---

## 👨🏾‍🏫 Learning Activities

| Activity                  | Description                                                     | Time   |
|--------------------------|------------------------------------------------------------------|--------|
| Scene Setup              | Add and align 3 floor tiles along the Z-axis                    | 10 min |
| Script Review            | Explain the concept of tile recycling before implementation      | 5 min  |
| Script Implementation    | Attach `MoveTile.cs` to each tile prefab                         | 10 min |
| Create TileManager       | Add `TileManager.cs` to handle recycling logic                   | 10 min |
| Test and Iterate         | Observe scrolling effect, adjust spacing and speed              | 10 min |
| Wrap-Up Discussion       | Discuss performance and endless variation ideas                 | 10 min |

---

## Script 1: `MoveTile.cs`

### 📜 Attach This Script to Each Terrain Tile

```csharp
using UnityEngine;

public class MoveTile : MonoBehaviour
{
    public float speed = 10f;

    void Update()
    {
        transform.Translate(Vector3.back * speed * Time.deltaTime);
    }
}
```

---

## Script 2: TileManager.cs
### 📜 Attach This Script to an Empty GameObject Named TileManager

```csharp
using UnityEngine;

public class TileManager : MonoBehaviour
{
    public Transform[] tiles; // 3 terrain tiles, assigned in Inspector
    public float tileLength = 10f; // Z-size of each tile
    public float resetZ = -15f;    // Z-position at which tiles reset
    public float forwardOffset = 30f; // How far to move the tile forward

    void Update()
    {
        foreach (Transform tile in tiles)
        {
            if (tile.position.z < resetZ)
            {
                tile.position += Vector3.forward * forwardOffset;
            }
        }
    }
}
```

---

## Scene Setup Instructions
- Create 3 floor tiles as flat cubes or stretched planes (10x1x10 or similar).
- Align them one after another along the Z-axis (e.g., Z = 0, 10, 20).
- Attach the MoveTile script to each tile.
- Create an Empty GameObject called TileManager.
- Drag the 3 tiles into the tiles array in the TileManager script component.

## 💡 Key Considerations
- Start with 3 tiles to keep logic simple and avoid visual gaps.
- Don't move the player on Z — let the world handle the illusion of speed.
- Avoid spawning/destroying tiles every frame. Reuse them with position resets.
- This technique is the gateway to advanced object pooling.

## Optional Extensions
- Add visual markers on each tile to see the recycling in action.
- Insert obstacles or pickups on the tiles and see them cycle, too.
- Vary tile visuals slightly (different textures) for a richer experience.