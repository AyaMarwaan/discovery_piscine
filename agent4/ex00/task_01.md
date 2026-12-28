# Robotics Lesson & Quiz Generator

## Task Name
Robotics Lesson & Quiz Generator

## Context
Every week I prepare hands-on robotics, Arduino, and block-programming lessons for elementary and middle school students (grades 3–9). Turning raw topic notes into a structured mini-lesson with comprehension questions takes time, so automating it lets me focus on teaching and lab prep.

## Input
A short line containing: grade level, topic/component name, kit/platform (e.g., Arduino Uno, MRT, PictoBlox, Scratch), and lesson duration.

## Expected Output
A clean, ready-to-use lesson outline in plain text containing:
1. Lesson Title & Learning Objective (1 sentence)
2. Step-by-Step Activity Outline (3–4 short bullet points)
3. Two comprehension-based quiz questions with short answer keys
Tone: encouraging, clear, and age-appropriate. Length: max 200 words.

## Constraints
- Never invent hardware specs or commands not relevant to the specified kit.
- Keep explanations simple enough for the requested grade level.
- Respond in the same language as the input (Arabic or English).
- Plain text only: no Markdown bolding (**), no hashtags (#).

## Example
**Input:**
Grade 6, Ultrasonic Sensor (HC-SR04), Arduino Uno, 45 minutes

**Ideal output:**
Title: Teaching Robots to See Distance
Objective: Students will understand how sound waves measure distance and build a simple distance alert using the HC-SR04 sensor.
Activity Outline:
- 0-10 min: Explain echolocation analogy (like bats) and wire VCC, GND, Trig, Echo to Arduino Uno.
- 10-30 min: Write simple code to print distance in cm on the Serial Monitor.
- 30-45 min: Challenge students to light an LED when an object is closer than 15 cm.
Quiz Questions:
1. Why does the sensor have both a Trig and an Echo pin? (Answer: Trig sends the sound wave; Echo receives the bounce.)
2. What happens if you swap GND and VCC? (Answer: The sensor will not power properly and may get damaged.)
