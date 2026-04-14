<img src="https://github.com/Hgp-GeniusLabs/Curriculum/blob/10734f2c827128dde773ea4f266d154d46977866/Org-Wide/Assets/hgp_logo_original.png" width="150"/>

# Lesson Plan: Generative AI for Music and Audio

## **Duration:**
2.5 hours (150 minutes)

## **Lesson Overview:**
This lesson introduces geniuses to how AI can create music and audio. Geniuses will explore collaborative beat-making, use a Python library to generate random melodies, and design their own mini AI music projects while discussing the creative limits and opportunities of AI in music.

## **Objectives:**
- Understand how AI can generate music and audio.
- Use basic Python tools to generate simple audio and melodies.
- Build and share an AI-powered random music generator.
- Reflect on creativity and limitations in AI for music.

## **Materials:**
- Computers with Python, VSCode, and Mingus installed (`pip install mingus`)
- Free MIDI player software (or web-based MIDI player)
- Headphones or speakers for playback
- Projector or screen for sharing outputs

## **Standards:**
- ISTE Standards: Innovative Designer, Creative Communicator
- CSTA Standards: 2-AP-10 (Use libraries and existing code), 1B-CS-02 (Modeling and simulation through programming)

## **Lesson Activity:**

### 1. **Introduction & Physical Activity: "Human Beatbox Chain" (Time: 30 minutes)**
   - **Objective:** Experience collaborative, generative rhythm-building.
   - Each genius creates a unique sound (clap, snap, hum, beat, etc.).
   - Build a chain: go around, each adding on to the pattern—like AI music, creating complex patterns from simple building blocks.
   - **Debrief:** How did the group’s music evolve? How is AI music built on patterns and memory?

### 2. **Code Along: Simple Melody Generator in Python (Time: 60 minutes)**
   - **Objective:** Use Python and Mingus to build a random melody generator.
   - Ensure all geniuses have Mingus installed.
   - Walk through the following code:
     ```python
     from mingus.containers import Bar
     from mingus.midi import midi_file_out
     import random

     notes = ["C", "D", "E", "F", "G", "A", "B"]
     bar = Bar()
     for i in range(8):
         n = random.choice(notes)
         bar + n
     midi_file_out.write_Bar("random_melody.mid", bar)
     print("Melody saved to random_melody.mid!")
     ```
   - Demonstrate how to play `.mid` files in a free MIDI player or online.

### 3. **Guided Practice & Mini Project: "Style My Melody" (Time: 45 minutes)**
   - **Objective:** Apply creative direction to AI music generation.
   - Each genius selects a "style": e.g., focus on minor notes, introduce repeated patterns, change rhythm by adjusting note durations, etc.
   - Update code to match their style and create a unique melody.
   - Save the tune as a MIDI file and share/play it in class.

### 4. **Wrap-up & Discussion (Time: 15 minutes)**
   - **Objective:** Reflect on creative results and AI’s role in music.
   - Share surprising or inspiring melodies.
   - Discuss: What are some current limits of AI-generated audio? What kinds of music projects could AI do in the future?

## **Assessment:**
- Participation in the beatbox chain and coding exercises.
- Completion and playback of a custom AI-generated melody.
- Presentation of style choices and reflection on the process.

## **Extra Activities:**
- Chain melodies from multiple geniuses into one longer song.
- Experiment with adding percussion notes or non-Western scales.
- Brief research: What are advanced AI music models like Google Magenta?

## **Reflection / Takeaways:**
- What worked well: The physical music-making warmed up the group and made patterns tangible; coding connected logic to creativity.
- Improvements: Allow extra time for installing MIDI players or troubleshooting playback issues.
- Next time: Consider more advanced melody/track generation, or introduce AI tools that generate audio in real-time.
