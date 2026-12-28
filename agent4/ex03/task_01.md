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


---

## Tool 01

**Prompt used to generate tool_01.py:**
Based on `tool_template.py` and my `task_01.md` specification, write a Python script named `tool_01.py` that asks the user for a grade level, robotics topic, kit/platform, and duration, calls Groq (`openai/gpt-oss-120b`) with my lesson-generator system prompt, prints the output, and injects it cleanly between `<!-- TOOL_01_OUTPUT_START -->` and `<!-- TOOL_01_OUTPUT_END -->` in `dashboard/index.html` using `html.escape()`.

**What you had to fix and how many iterations it took:**
It took 2 quick iterations: switching the model from the deprecated `llama-3.3-70b-versatile` to `openai/gpt-oss-120b`, raising `MAX_TOKENS` to 1000 so reasoning tokens do not cut off the quiz answers, and escaping HTML characters safely before injecting into `dashboard/index.html`.

**Why this tool is useful for you specifically (2 sentences):**
It saves me significant weekly preparation time by turning a single line of class notes into a structured, grade-appropriate robotics lesson and comprehension quiz. Because the constraints block raw Markdown and irrelevant hardware details, the result is immediately usable in my classroom dashboard.


---

## Dashboard

**Prompt used to generate the dashboard design:**
Design a clean, responsive personal dashboard (`dashboard/index.html` and `dashboard/style.css`) for Aya, a Robotics Coach and AI Educator, with a concise tagline describing the toolkit. Include a 6-card `My SKILLS.md Collection` grid (Journalist, HR Recruiter, Communications, Sales Representative, Tool 01 — Lesson Generator, Tool 02 — Parent Updates) each with a one-line description. Add two live tool cards containing the exact HTML comment markers `<!-- TOOL_01_OUTPUT_START -->` / `<!-- TOOL_01_OUTPUT_END -->` and `<!-- TOOL_02_OUTPUT_START -->` / `<!-- TOOL_02_OUTPUT_END -->` using an indigo and teal professional palette.

**Final reflection (6 sentences):**
This week I moved from typing simple browser prompts to building complete, grounded AI agents powered by Python and structured `SKILLS.md` specifications. Across the four fictional desks—journalist, HR recruiter, communications, and sales—I learned that precise constraints, instruction hierarchy, and real external data determine whether an AI is trustworthy or invents facts. What surprised me most was how strongly small wording changes in a system prompt shape tone, structure, and reliability, and how writing clear specifications makes generating working code with AI effortless. In this final project, I built two personal tools I can genuinely use every week for robotics lesson preparation and parent progress messages. Going forward, I plan to keep applying this exact pattern—write a clear specification, feed real data, and wrap it in a simple script—whenever a repetitive task appears in my teaching or AI engineering work. I now see that an AI agent is not just a chatbot, but a purposeful system that reads context, follows rules, calls a model, and produces an actionable result.
