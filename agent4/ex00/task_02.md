# Parent Progress Update Writer

## Task Name
Parent Progress Update Writer

## Context
After robotics sessions and exams, I regularly send short WhatsApp updates to students' parents about schedules, exam formats, and student progress. Writing each message individually while keeping a warm, professional tone takes repetitive effort every week.

## Input
Student name, class/topic covered, what went well, one area to improve, and optional next-step note (e.g., upcoming quiz date).

## Expected Output
A warm, polite, concise parent message in plain text, 4–6 short lines maximum, ready to copy and paste directly into WhatsApp. Tone: respectful, supportive, and clear.

## Constraints
- Only use facts provided in the input; never invent grades, dates, or behaviors.
- Respond in the same language as the input (Arabic or English).
- Do not include placeholders in brackets like [Date] or [Teacher Name].
- Plain text only: no Markdown formatting (** or #).

## Example
**Input:**
Student: Omar, Topic: Scratch loops and animations, Did well: built his first moving sprite project independently, To improve: debugging loop timing, Next note: short practical quiz next Tuesday.

**Ideal output:**
Hello Omar's parent,
Today Omar worked on Scratch loops and animations and successfully built his first moving sprite project independently.
We are continuing to practice debugging loop timing so his animations run smoothly.
Just a quick reminder that there will be a short practical quiz next Tuesday.
Thank you for your continued support!
