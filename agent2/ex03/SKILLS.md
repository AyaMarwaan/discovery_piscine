# SKILLS.md - Communications

## Persona Combination

**What worked, what conflicted, how Test C compares (3 sentences):** Combining both personas worked well because Test C kept all the scannable HR sections (Team & Mission, Contract Details, Required Skills, Nice to Have) while using a much warmer, human voice than Test A. The main conflict was length and tone: the journalist persona in Test B prefers long narrative paragraphs and storytelling without bullet points, whereas the HR persona in Test A requires short, objective, scannable labels. Compared with A, Test C is much more engaging and human, and compared with B, it is far more structured and ATS-friendly.

**Which instruction the AI prioritized in Test C (1 sentence):** In Test C the AI prioritized structure, because it organized the output into clearly labeled HR sections and lists first and layered the journalist's engaging voice inside them.

---

## Instruction Hierarchy

**What changed and why hierarchy matters (2 sentences):** In Step 1 the AI managed to stay within 5 lines with an engaging opening, while in Step 2 it followed the explicit structure even more tightly by shortening the hook and mapping each line directly to its assigned role (opening, role/requirements, call to apply). Stating the hierarchy explicitly matters because otherwise the model decides on its own which instruction to drop, and that choice can change from run to run.

**Which instruction takes priority in a job posting, and why (1 sentence):** Structure should take priority, because a posting must be scannable and readable by ATS software before its style can persuade anyone.

---

## First Posting

**Why I chose that specific excerpt as style reference (1 sentence):** I chose a short, punchy editorial paragraph because it demonstrates direct, active voice, clear ownership, and human warmth without sounding overly informal or violating business clarity.

**How the style reference changed the output (2 sentences):** Instead of producing generic buzzwords, the AI mirrored the concise rhythm and grounded tone of the excerpt—delivering a strong title ("Own the Core of Our New Data Pipeline") and a crisp two-sentence pitch. Giving a concrete example removed ambiguity and kept the voice consistent while strictly following the required HR structure.

---

## Publish It

**What surprised me about how the AI handled the language change (2 sentences):** I was surprised that the Arabic postings consumed more tokens than the English ones, causing the later Arabic outputs (Position 2 and Position 3) to get cut off mid-sentence because of the `MAX_TOKENS = 600` limit. Also, in Arabic the model occasionally slipped back into Markdown (`**`) and mixed English section labels (`Required skills`, `Nice to have`) into the Arabic text, proving that negative formatting constraints and token limits need to be tuned specifically for non-English generation.

**3 tips for consistent content across different inputs:**

1. Always define an explicit hierarchy rule so the model knows which constraint wins when two instructions collide.
2. Include a concrete style reference excerpt (few-shot prompting) rather than vague adjectives like "engaging" or "professional."
3. Test your prompt against radically different inputs (technical, creative, management, and non-English languages) and increase `MAX_TOKENS` when generating Arabic text to prevent mid-sentence cutoffs.