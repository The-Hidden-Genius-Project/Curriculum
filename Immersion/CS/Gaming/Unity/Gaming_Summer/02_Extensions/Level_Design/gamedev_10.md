# 🧩 Unity Roll-A-Ball Genre Extensions Curriculum

This curriculum is designed to help Geniuses explore different genres by building upon Unity's classic *Roll-a-Ball* tutorial. Each lesson introduces game mechanics tied to a genre and challenges students to implement them using modular scripts and Unity Editor configurations.

---

## 🎮 Endless Runner Genre Extension: Modifying Your Level Design (3-Part Lesson)

### Overview
In this three-part lesson, Geniuses will transform their existing Roll-a-Ball project into the Endless Runner genre. This lesson focuses on level layout, terrain shaping, and Unity Editor design techniques. Each part takes place during a single instructional day, divided into three one-hour sessions with short breaks in between.

### Objective
By the end of the lesson, Geniuses will:
- Understand Endless Runner design conventions.
- Create a sloped, forward-scrolling level that simulates continuous movement.
- Prepare their scene for further scripting and genre-based challenges.

### Key Terms
- **Endless Runner**: A game genre where the player constantly moves forward through a procedurally generated or looped level.
- **Slope/Terrain**: Angled surfaces designed to direct the movement of the player.
- **Trigger**: A collider that detects events (e.g., reaching a new tile or level chunk).
- **Prefab**: A reusable GameObject template in Unity.
- **Track Segment**: A section of the game level that the player moves across.

---

## 🧱 Part 1 – Instruction + Live Build (1 Hour)

### Topics Covered
- Genre expectations of Endless Runners
- Design flow and layout theory
- Unity Terrain vs. Mesh for runners

### Live Demo Instructions (Unity Editor)
1. **Create a New Scene or Additive Scene** for Endless Runner.
2. **Create a flat base platform**: GameObject > 3D Object > Cube
   - Scale it to (20, 1, 40) — this will be a starting track.
3. **Angle the track**: Rotate slightly on the X-axis (e.g., 10° downward).
4. **Duplicate the platform** a few times to create a visual sense of flow.
5. **Create walls/barriers**: Add additional cubes on the sides to keep the ball on the path.
6. **Use empty GameObjects** as segment markers or triggers.
7. Group platform chunks and convert them to a **Prefab** (e.g., “TrackSegment”).

### Class Discussion Prompt
- “Why do you think a sloped angle adds to the Endless Runner feel?”
- “What happens if there’s no edge or obstacle—how does challenge come into play?”

---

## 💻 Part 2 – Scripting the Scrolling Track (1 Hour)

### Objective
Geniuses will script the illusion of an endless track using modular segments that reposition or spawn.

### Code Setup Instructions
```csharp
// TrackScroller.cs
using UnityEngine;

public class TrackScroller : MonoBehaviour
{
    public GameObject[] trackSegments; //The square brackets denote an array, which allows you to add multiple objects to this variable
    public float scrollSpeed = 10f;
    private float zResetPos = -60f;
    private float zStartPos = 60f;

    void Update()
    {
        foreach (GameObject segment in trackSegments)
        {
            segment.transform.Translate(Vector3.back * scrollSpeed * Time.deltaTime);

            if (segment.transform.position.z <= zResetPos)
            {
                Vector3 newPos = segment.transform.position;
                newPos.z = zStartPos;
                segment.transform.position = newPos;
            }
        }
    }
}
```

### Unity Editor Config
1. Attach the **TrackScroller.cs** script to an empty GameObject (e.g., `TrackManager`).
2. Assign at least 3 track segments to the `trackSegments` array in the Inspector.
3. Test run in **Play Mode**.

### Troubleshooting Tips
- Ensure all track segments have the same Z spacing.
- Visual glitches? Use `Gizmos.DrawCube()` to debug segment bounds.

---

## 🛠️ Part 3 – Independent Build Time + Coaching (1 Hour)

### Goals
- Refine level layout.
- Experiment with visual design and new obstacles.
- Add initial player spawn point at the top of the sloped path.

### Suggested Build Challenges
- Add environment decoration (trees, neon lights, lane markings).
- Build and test a 5-segment loop.
- Begin prototyping barriers or jumpable gaps.

### Educator Prompts
- “How does your current design encourage reaction speed?”
- “Can your design support future powerups or enemies?”

---

## ✅ End-of-Day Wrap Up (Optional Reflection)
- 2-minute micro-pitches of what each Genius built
- Screenshot sharing and Unity project commits
- Peer feedback: "What feels *fast*, *dangerous*, or *rhythmic* about your level?"

---

## 🧠 Considerations
- **Varying Skill Levels:** Some Geniuses may finish early or struggle with Unity Editor navigation—prepare scaffolded extension or support prompts.
- **Camera Setup:** Endless Runners typically require a dynamic camera angle; consider whether you'll cover Cinemachine in later lessons.
- **Platform Repetition:** Make sure segments are designed in a way that visually breaks repetition (use decals, random props, lighting shifts).
- **Physics Tweaks:** Depending on slope steepness, the ball might accelerate too quickly—adjust drag or Rigidbody settings as needed.
- **Art Asset Management:** Encourage students to reuse or re-skin platform prefabs creatively without bloating project size.
- **Scene Organization:** Reinforce naming conventions and use of empty GameObjects as containers for clarity.
- **Time Management:** Keep track of how long students spend on decoration vs functionality—functionality first, then flair.
