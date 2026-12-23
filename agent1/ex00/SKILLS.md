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
