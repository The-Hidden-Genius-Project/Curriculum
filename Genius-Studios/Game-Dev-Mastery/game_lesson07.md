# Chapter 7: It’s All in the Details – Characters & Objects

## Lesson Plan: Designing Characters and Interactive Objects

### Objective:
- Understand how characters and objects shape player experience and game identity.
- Explore the role of character design, animation, and item placement.
- Begin integrating character prototypes and interactive items into a game environment.

### Materials Needed:
- Whiteboard/digital board
- Character/object design worksheets
- Projector for showing visual examples
- Unity access with sample assets or sprites

---

### **Total Lesson Time: 75 minutes**

### Lesson Breakdown:

1. **Introduction to Characters & Objects in Games (10 minutes)**
   - Discuss character types: protagonists, NPCs, enemies.
   - Objects: items, tools, power-ups, obstacles.
   - Show examples: *Celeste* (Madeline’s mechanics & character arc), *Hollow Knight*, *Among Us*.

2. **Character Design Deep Dive (15 minutes)**
   - How to communicate personality through:
     - Silhouette and shape language
     - Color and clothing
     - Movement style and idle animations
   - Group brainstorm: What visual traits make characters memorable?

3. **Objects with Purpose (10 minutes)**
   - Items are not just “stuff” — they should reflect the world.
   - Design objects that tell a story: broken sword, ancient coin, glitching tech.
   - Use examples from *The Legend of Zelda*, *Dead Space*, *BioShock*.

4. **Character Relationships and Game Mechanics (10 minutes)**
   - How do characters and items interact?
   - Companion NPCs, enemy types, puzzle tools, or stat boosters.
   - Discussion: What makes an object or character feel “alive” or impactful?

5. **Workshop: Character & Object Pitch (25 minutes)**
   - Students create a one-page pitch with:
     - A character sketch or description
     - One key object that connects to the character’s journey or gameplay
     - Movement or interaction notes (What can this character do? What does the object do?)
   - Peer feedback in small groups

6. **Wrap-Up & Transition (5 minutes)**
   - Discuss next steps for bringing characters into the game world.
   - Explain Unity implementation for the following practice exercise.

---

## **Practice Exercise (Untimed): “Playable Character & Interactive Item” in Unity**

### Objective:
- Prototype a basic character and an interactive object within a Unity scene.

### Instructions:

1. **Character Setup**
   - Create a character GameObject with:
     - A 2D sprite or 3D model (simple capsule or cube if needed)
     - Basic player movement script (walk/run/jump)
     - Animator Controller with at least 2 states (Idle + Walk or Jump)

2. **Object Design**
   - Design one interactive object that connects to gameplay:
     - Key that opens a door
     - Power-up that increases speed
     - Puzzle trigger like a lever or switch

3. **Interaction Implementation**
   - Use `OnTriggerEnter` or `OnCollisionEnter` to detect interaction
   - Write a script that causes an effect:
     - Changes scene
     - Destroys an obstacle
     - Triggers animation or sound

4. **Visual Feedback**
   - Add visual cues: glow, particle effect, highlight, or sound effect on pickup/use
   - Optional: small UI update (score, inventory, item icon)

5. **Reflection Prompts (Optional)**
   - How does your character stand out from others in existing games?
   - Does your item add challenge, reward, or narrative value?
   - How might this character/item evolve over the course of a full game?

---

This lesson empowers students to begin shaping the **moment-to-moment player experience** with characters and objects that reflect their creative voice and technical growth.