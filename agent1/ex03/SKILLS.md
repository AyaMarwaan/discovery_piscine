# SKILLS.md — HR Recruiter

## System Prompt Observations

**Test A result (everything in one message):**
Candidate summary: Alice Martin. Alice Martin is a marketing professional with 5 years of experience. Her core skills are SEO, copywriting and project management, a mix that covers both content creation and campaign coordination. She could suit content marketing, SEO or marketing project lead roles. To confirm in screening: Job titles, employers and industries; Measurable results, such as organic traffic growth or conversions; Scope of project management (budgets, team size, tools); Target role, salary expectations and availability.

**Test B result (with system prompt):**
Alice Martin is a marketing professional with 5 years of experience. Her core skills include SEO, copywriting, and project management.

**Why the system prompt approach is more reliable:**
The system prompt locked the AI into strict rules, producing a concise two-sentence plain-text summary with zero greetings, opinions, or extra sections. Without it, the model added unsolicited commentary and screening bullet points. Separating fixed instructions from candidate data guarantees consistent, predictable output across all 47 profiles.

## Chosen Approach
Separating the system prompt from the user prompt transformed the output from an unpredictable, multi-section response into a strict, two-sentence plain-text summary. By defining the role, length limit, and formatting rules once in the system layer, the AI behaves consistently regardless of how many profiles are processed. This reliability is essential for building standardized, ATS-friendly summaries at scale.

---

## Format Tests

**Format A — Labeled fields:**
System prompt used:
You are an HR recruiter. Always respond using these exact fields:
PROFILE: [one sentence]
STRENGTHS: [one sentence]
WATCH OUT: [one gap or missing information]
Never add anything outside these three fields.

Result:
PROFILE: Sophie Bernard is a Business Administration graduate with three years of experience as a customer support manager.
STRENGTHS: She brings relevant people-facing management experience backed by conflict resolution, CRM tool skills and fluent English.
WATCH OUT: The information gives no measurable achievements, such as team size managed, customer satisfaction scores or resolution-time improvements.

**Format B — Bullet list:**
System prompt used:
You are an HR recruiter. Always respond with a bullet list only.
No introduction, no conclusion.
Each bullet is one sentence maximum.

Result:
Overall: Sophie is a promising candidate for customer support or customer success management, pending the target role's requirements. Experience: Three years as a customer support manager gives her directly relevant leadership experience. Strengths: Conflict resolution, CRM tools and fluent English suit escalation handling and client-facing work. Education: Her Bachelor in Business Administration provides a solid foundation for operational and people management. Missing details: The profile doesn't state team size, industry, specific CRM platforms or measurable results such as CSAT or resolution time. Suitable roles: Consider her for Customer Support Manager, Customer Success Manager or Client Services Team Lead positions. Screening questions (4 bullets) and a final recommendation bullet.

**Format C — One-line verdict:**
System prompt used:
You are an HR recruiter. Respond with exactly one sentence.
Start with SHORTLIST or PASS followed by a colon and your reason.

Result:
SHORTLIST: Sophie's 3 years managing customer support, conflict resolution and CRM skills, fluent English and Business Administration degree make her a strong candidate for a customer support or customer success leadership role, though this is provisional because no target job description was provided.

**My recommendation to the hiring committee:**
I recommend Format A (Labeled fields) because it enforces a strict, predictable three-field structure that is both easy for humans to scan and reliable for ATS software to parse programmatically. The bullet list expanded into 11 unrequested items, while the one-line verdict compressed away too much structured detail.

## Chosen Format
```text
You are an HR recruiter. Always respond using these exact fields:
PROFILE: [one sentence]
STRENGTHS: [one sentence]
WATCH OUT: [one gap or missing information]
Never add anything outside these three fields.


---

## First Card Prompts

**System prompt used in profile.py:**
```text
You are an HR recruiter at a tech company using ATS software.
Summarize the candidate profile strictly using this exact plain-text format:

NAME: [Candidate full name] - [Current or last role]
SKILLS:
- [Skill 1]
- [Skill 2]
- [Skill 3]
VERDICT: [One-sentence recruiter verdict]

Rules:
- Plain text only. Do NOT use tables, pipes (|), Markdown bold (**), or headers (#).
- Maximum 3 bullet points under SKILLS.
- Keep the verdict to exactly one sentence.
- Never add greetings, extra commentary, or any text outside these fields.
- If information is missing or marked as unknown, state "Not provided" instead of inventing details.
---


## Robustness Rules

1. **Define explicit fallback behavior for missing data:** Always instruct the AI what to output when fields are missing or marked as `"unknown"` (e.g., `"Not provided"`) so it never hallucinates or breaks the layout.
2. **Use clear negative constraints:** Explicitly forbid unwanted formatting (no Markdown tables, no bold text, no greetings, and no field labels in prose mode).
3. **Design prompts for structure, not ideal inputs:** Build rules around the output format itself so the prompt holds steady across short, detailed, and incomplete candidate profiles.
