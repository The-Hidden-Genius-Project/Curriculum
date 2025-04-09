# Chapter 9: Rules of Play – Game Structure

## Lesson Plan: Building the Foundation of Gameplay

### Objective:
- Understand the core rules, structures, and progression systems that guide gameplay.
- Differentiate between formal and dramatic elements of game structure.
- Begin constructing structured gameplay using state-based logic in Unity.

### Materials Needed:
- Sample game flowcharts or level progression diagrams
- Whiteboard or digital board for group mapping
- Unity with simple state machines and condition scripts

---

### **Total Lesson Time: 75 minutes**

### Lesson Breakdown:

1. **Intro: What is Game Structure? (10 minutes)**
   - Formal structure: win/lose conditions, goals, progression
   - Dramatic structure: rising tension, conflict, resolution
   - Examples: *Celeste*, *Super Mario Bros.*, *Journey*

2. **Types of Game Structures (15 minutes)**
   - Linear: one path from start to finish
   - Branching: player choices lead to multiple outcomes
   - Open-world / sandbox: exploration with emergent structure
   - Progression loops (levels, waves, quests, etc.)

3. **Rule Types & Systems (15 minutes)**
   - Operational rules: how to play
   - Constitutive rules: game logic/math behind systems
   - Implicit rules: unwritten but expected (no cheating, sportsmanship)
   - Group activity: identify these rule types in a familiar game

4. **Workshop: Design a Simple Game Loop (20 minutes)**
   - Students work individually or in pairs to map out a basic game structure:
     - Start state, win/lose condition, progression triggers
     - What changes as the player advances?
   - Share & reflect on how structure drives player engagement

5. **Intro to Unity Implementation (10 minutes)**
   - Finite State Machines (FSMs) and game state examples
   - Transitioning between states (menu → play → pause → win/lose)
   - Show a basic Unity setup using a `GameManager` script

6. **Wrap-Up & Transition (5 minutes)**
   - Recap the importance of structure for both clarity and creativity
   - Setup Unity exercise where students begin to script their own game flow

---

## **Practice Exercise (Untimed): “Game State Manager” in Unity**

### Objective:
- Prototype a basic game with clearly defined states: Start, Play, Win, and Lose.

### Instructions:

1. **Scene Setup**
   - Create a Unity scene with:
     - A player GameObject
     - A goal object (e.g. a collectible)
     - A hazard (e.g. enemy or trap)

2. **Create a `GameManager` Script**
   - Use an enum to define game states: `Start`, `Playing`, `GameOver`, `Win`
   - Use `Update()` to check for transitions:
     - On collect → switch to `Win`
     - On damage → switch to `GameOver`

3. **UI Integration**
   - Add UI text that reflects the current game state
   - Buttons for “Restart” or “Try Again” (optional)

4. **Game Flow Control**
   - Freeze player controls when in `Start`, `Win`, or `GameOver` states
   - Only enable movement in `Playing` state

5. **Visual Feedback**
   - Optional: Fade in/out transition effects or screen overlays based on state

6. **Reflection Prompts (Optional)**
   - How does defining game states help organize your code and gameplay?
   - What’s one creative twist you could apply to your progression loop?

---

This chapter gives students a strong framework for how **rules create gameplay** and how structure can both constrain and empower creative choices in design.