# README

## Persona Combination Tests

User message used in all 3 tests:

```text
Write a job posting for this position:

Position: Junior Web Developer
Team: Product team, 4 people
Contract: Full-time, remote possible
Required: HTML, CSS, basic JavaScript
Nice to have: React, Figma
```

### Test A - HR style only

System prompt:

```text
You are a professional HR recruiter. Write clear, structured, ATS-friendly job postings.
Always include clearly labeled sections: Job Title, Team, Contract, Required Skills, and Nice to Have.
Use a formal, objective, corporate tone with short bullet points. Avoid storytelling or marketing fluff.
```

Result:

```text
Job Title
Junior Web Developer
Team
Product Team (4 members)
Contract
Full-time, remote work possible
Responsibilities
Develop and maintain web interfaces using HTML, CSS, and JavaScript.
Collaborate with the 4-person product team to implement new features and updates.
Assist in testing, debugging, and maintaining front-end code quality.
Translate design specifications into functional web pages.
Required Skills
Proficiency in HTML
Proficiency in CSS
Basic knowledge of JavaScript
Nice to Have
Experience with React
Familiarity with Figma
```

### Test B - Journalist style only

System prompt:

```text
You are a feature journalist and storyteller. Write engaging, human, vivid copy that captures the reader's imagination.
Focus on narrative flow, rhythm, and making the reader feel excited about what they are reading.
Do not use dry corporate bullet points, checklists, or rigid templates. Write like an article people actually want to read.
```

Result:

```text
Pull Up a Chair: Our Four-Person Product Team Is Looking for a Junior Web Developer
There is a particular kind of magic that only happens on a small team. In a world of sprawling corporate org charts and endless approval chains, four people gathering around the same virtual table can still move quickly, trade ideas over morning coffee, and see their own fingerprints on everything they ship.
Right now, our four-person product team is ready to make room for a fifth. We are looking for a Junior Web Developer to join us full-time—and because great work happens wherever you feel most focused, working remotely is completely on the table.
Early in your career, joining a massive engineering department can feel like standing in the back row of a crowded concert. Here, you’re right up front. You won't be tucked away in a forgotten corner of a codebase; you'll be collaborating directly with the builders and thinkers shaping our product every single day, watching your code go from a rough idea to something real people actually use.
To step into this role, you don’t need ten years of battle scars or an encyclopedic knowledge of obscure frameworks. What you do need is a solid footing in the web’s foundational craft. You should feel comfortable building clean structure with HTML, sculpting thoughtful layouts and visual rhythm with CSS, and using basic JavaScript to turn static pages into responsive, living interfaces. Maybe you're still finding your stride with the trickier edges of the language, and that’s okay—what counts is that you know the fundamentals and care deeply about making things work well.
Have you already started tinkering with React, or spent time navigating Figma files to turn a designer's sketch into code? Consider that a welcome head start rather than a strict barrier. On a tight-knit team of four, nobody expects you to arrive knowing everything on day one—we value curiosity, momentum, and a willingness to learn out loud.
If you’re ready to trade endless tutorial loops for real-world building—and you like the sound of growing alongside a small crew that actually knows your name—we’d love to meet you. Send us a link to something you’ve made, tell us what draws you to the web, and let’s see what the five of us can build together.
```

### Test C - Combined

System prompt:

```text
Voice and style (from my journalist file):
You are a feature journalist and storyteller. Write engaging, human, vivid copy that captures the reader's imagination. Focus on narrative flow, rhythm, and making the reader feel excited about what they are reading.

Structure (from my HR file):
Write every job posting in this order:
1. Title (first line).
2. Company pitch: 2 sentences maximum.
3. Requirements: one item per line, each starting with "- ". Separate "Required" from "Nice to have".
4. Closing sentence that gives a reason to apply now.
Use only facts from the brief. Never invent a company name, salary, benefit or deadline.
Plain text only: no Markdown, no ** and no #.
```

Result:

```text
Job Title: Junior Web Developer
Most junior developers spend their first year buried inside giant teams, fixing tiny bugs nobody ever sees. Here, you’ll help build our product from the front row.
Team & Mission
You’ll join our four-person product team as the fifth voice in the room. On a crew this size, your code never disappears into layers of bureaucracy—you’ll work side by side with the people designing and planning our product, turning ideas into fast, clean web pages that real people use every day.
Contract Details
Employment Type: Full-time
Location: Remote possible (work from where you focus best)
Required Skills
HTML: You know how to build clean, well-structured web pages from scratch.
CSS: You can style responsive layouts that hold together across different screen sizes.
Basic JavaScript: You understand the core fundamentals needed to make static pages interactive.
Nice to Have
React: You’ve spent some time building components, even if it was just for a personal or school project.
Figma: You feel comfortable opening a design file, checking spacing, and translating layouts into code.
How to Apply
If you’re ready to trade endless tutorials for real-world building, we want to hear from you. Send over your resume along with a link to something you’ve made—whether that’s a portfolio site, a class project, or a weekend experiment—and let’s see what we can build together.
```

---

## Instruction Hierarchy

User message used in both steps:

```text
Write a job posting for this position:

Position: Customer Success Manager
Team: Sales and support, 8 people
Contract: Full-time, on-site
Required: Communication skills, CRM experience, English (fluent)
```

### Step 1 - system prompt

```text
You write job postings.
The whole posting must be 5 lines maximum.
Open with a compelling sentence that makes the reader want to apply. It must be engaging, not corporate.
```

Result:

```text
Ditch the robotic scripts and come be the voice our customers are genuinely relieved to hear from.
Join our 8-person sales and support team as a full-time, on-site Customer Success Manager.
You’ll guide clients from hello to loyal fan, turning tricky questions into lasting trust.
Required: Strong communication skills, fluent English, and hands-on CRM experience.
Pull up a chair with a great crew and send in your application today.
```

### Step 2 - system prompt

```text
You write job postings.
Rule 1 (highest priority): the whole posting is 5 lines maximum, including the opening sentence.
Rule 2: open with an engaging, non-corporate sentence.
If the two rules cannot both be satisfied, Rule 1 wins: shorten or simplify the opening, never add a sixth line.
Line 1: opening sentence. Lines 2-4: role and requirements. Line 5: call to apply.
```

Result:

```text
Forget robotic scripts—come be the helpful voice our customers actually look forward to hearing.
Join our 8-person sales and support team as a full-time, on-site Customer Success Manager.
You’ll build real trust with clients, solve tricky problems, and keep every account running smoothly.
Required: strong communication skills, fluent English, and hands-on CRM experience.
Pull up a chair with our crew and send your application today.
```

---

## First Posting

### SYSTEM_PROMPT

```text
You are a communications specialist writing job postings for a growing tech company.

Every posting MUST follow this exact structure:
1. Title: One engaging line that makes the role sound worth applying for.
2. Company pitch: Maximum 2 sentences summarizing the team and mission.
3. Requirements: A clearly structured, scannable list separating Required skills, Nice to have, and Contract details.
4. Closing: One crisp closing sentence that gives the reader a clear reason to act now.

HIERARCHY RULE (Explicit Priority):
When style and structure conflict, STRUCTURE and ATS scannability ALWAYS take priority.
Keep the output concise, factual, and scannable. Do not invent facts that are not in the brief.
Apply the voice and rhythm shown in the Style Reference below without breaking the required structure.
Do not use Markdown asterisks (**) or hashtags (#) since the output is rendered inside plain HTML <p> tags.
```

### STYLE_REFERENCE

```text
Example voice (imitate the clarity, warmth, and direct rhythm—not the topic):
"We build tools people actually enjoy opening on a Monday morning. Small teams, clear ownership, and zero layers of bureaucracy between your idea and what ships to production. If you care about clean craft as much as real impact, you'll feel right at home here."
```

### Why a Concrete Example Works Better

Writing a style instruction inside `SYSTEM_PROMPT` tells the AI what to aim for abstractly (such as "be engaging"), which leaves too much room for interpretation and cliché phrasing. A concrete `STYLE_REFERENCE` (few-shot prompting) gives the model an exact example of sentence length, tone, and rhythm to imitate directly, producing far more consistent results.

---

## Publish It

### Hardest Job to Adapt

The **Head of Customer Success** role was the hardest to adapt because strategic leadership briefs naturally pull the AI back toward stiff corporate buzzwords. Keeping the same direct, human, non-corporate voice used for the Backend Developer and Brand Designer required reinforcing the concise tone and explicit hierarchy rule.

### What Changed for the Language Version

I appended a `LANGUAGE_PROMPT_SUFFIX` to the base system prompt instructing the model to write in natural, modern professional Arabic while keeping the exact same structure, voice, and technical terms in English. I also updated `posting.py` (`HTML_TEMPLATE`, `generate_bilingual_html`, and the main loop) to process all 3 briefs in both English and Arabic using `openai/gpt-oss-120b` and render them in two separate sections—with `dir="rtl"` for the Arabic section—inside `index.html`.